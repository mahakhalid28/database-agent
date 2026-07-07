from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import tools

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
llm_with_tools = llm.bind_tools(tools)

response = llm_with_tools.invoke("Show me all customers from Pakistan")

print("=" * 60)
print("1. THE TYPE OF THIS OBJECT")
print("=" * 60)
print(type(response))
# Tells you the exact Python class — usually <class 'langchain_core.messages.ai.AIMessage'>

print("\n" + "=" * 60)
print("2. .content — the main text/structured reply")
print("=" * 60)
print(response.content)

print("\n" + "=" * 60)
print("3. .tool_calls — what tools it wants to call, if any")
print("=" * 60)
print(response.tool_calls)

print("\n" + "=" * 60)
print("4. .response_metadata — info ABOUT the response")
print("=" * 60)
print(response.response_metadata)
# Often includes: finish_reason, model name, safety ratings, etc.

print("\n" + "=" * 60)
print("5. .usage_metadata — token counts (useful for cost tracking)")
print("=" * 60)
print(response.usage_metadata)
# Shows input_tokens, output_tokens, total_tokens

print("\n" + "=" * 60)
print("6. .id — unique ID for this specific message")
print("=" * 60)
print(response.id)

print("\n" + "=" * 60)
print("7. ALL attributes at once (the full raw object)")
print("=" * 60)
print(response)
# This dumps everything LangChain knows about this message object

print("\n" + "=" * 60)
print("8. As a plain dictionary (sometimes easier to read)")
print("=" * 60)
import json

print(json.dumps(response.model_dump(), indent=2, default=str))
# .model_dump() converts the object into a plain dict
# default=str handles any values that aren't normally JSON-friendly
