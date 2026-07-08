from mcp.server.fastmcp import FastMCP
from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri("sqlite:///sample.db")

mcp = FastMCP("SQLDatabase")


@mcp.tool()
def get_schema() -> str:
    """
    Get the full schema of the database: all table names, their columns,
    and their data types. ALWAYS call this first before writing any SQL,
    so you know exactly what tables and columns exist.
    """
    print("  [MCP Server] get_schema called")
    return db.get_table_info()


@mcp.tool()
def run_sql_query(query: str) -> str:
    """
    Run a SQL query against the database and return the results.
    Only use SELECT statements to read data — do not use this to modify data.
    The query must use exact table and column names from get_schema.
    """
    print(f"  [MCP Server] run_sql_query executing: {query}")

    cleaned_query = query.strip().upper()
    if not cleaned_query.startswith("SELECT"):
        return (
            "Error: Only SELECT queries are allowed. This query was blocked for safety."
        )

    try:
        result = db.run(query)
        return result
    except Exception as e:
        return f"Error running query: {str(e)}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
