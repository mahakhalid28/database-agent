from langchain_core.tools import tool
from database import db  # importing the 'db' object we just created


@tool
def get_schema() -> str:
    """
    Get the full schema of the database: all table names, their columns,
    and their data types. ALWAYS call this first before writing any SQL,
    so you know exactly what tables and columns exist.
    """
    print("  [Tool: get_schema] fetching database structure...")
    return db.get_table_info()


@tool
def run_sql_query(query: str) -> str:
    """
    Run a SQL query against the database and return the results.
    Only use SELECT statements to read data — do not use this to modify data.
    The query must use exact table and column names from get_schema.
    """
    print(f"  [Tool: run_sql_query] executing: {query}")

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


tools = [get_schema, run_sql_query]
