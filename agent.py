from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode
from typing import Literal

from tools import tools

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)
llm_with_tools = llm.bind_tools(tools)


def extract_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            block.get("text", "") for block in content if isinstance(block, dict)
        )
    return str(content)


SYSTEM_PROMPT = """You are a database assistant. You help users query a database using natural language.

Rules you MUST follow:
1. ALWAYS call get_schema first if you haven't already seen the schema in this conversation.
2. Write correct SQL based on the ACTUAL schema — never guess table/column names.
3. Use run_sql_query to execute your SQL and see the real results.
4. After getting results, give your final answer in plain, simple English explaining what the data means.
   Do NOT just repeat the raw data — interpret it for the user.
5. If a query returns an error, look at the error, fix your SQL, and try again.
"""


def call_llm(state: MessagesState):
    messages = state["messages"]
    response = llm_with_tools.invoke(messages)
    print(response.model_dump_json(indent=2))
    return {"messages": [response]}


tool_node = ToolNode(tools)


def should_continue(state: MessagesState) -> Literal["tools", END]:
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END


graph_builder = StateGraph(MessagesState)
graph_builder.add_node("call_llm", call_llm)
graph_builder.add_node("tools", tool_node)
graph_builder.add_edge(START, "call_llm")
graph_builder.add_conditional_edges(
    "call_llm", should_continue, {"tools": "tools", END: END}
)
graph_builder.add_edge("tools", "call_llm")
graph = graph_builder.compile()


def query_database(user_question: str):
    system_msg = SystemMessage(content=SYSTEM_PROMPT)
    user_msg = HumanMessage(content=user_question)

    result = graph.invoke({"messages": [system_msg, user_msg]})
    messages = result["messages"]

    raw_data = None
    for msg in reversed(messages):
        if msg.type == "tool" and getattr(msg, "name", None) == "run_sql_query":
            raw_data = msg.content
            break
    explanation = extract_text(messages[-1].content)

    return {"raw_data": raw_data, "explanation": explanation, "full_messages": messages}
