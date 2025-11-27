"""SQL Tools Integration - Step 3 of SQL Agent Tutorial.

This module sets up the SQL database toolkit with query, schema, and validation tools.
"""

from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from langchain_core.language_models import BaseLanguageModel


def get_sql_toolkit(db: SQLDatabase, llm: BaseLanguageModel) -> SQLDatabaseToolkit:
    """Create SQL database toolkit with all necessary tools.

    The toolkit includes:
    - sql_db_query: Execute SQL queries (SELECT only for safety)
    - sql_db_schema: Get schema information for specified tables
    - sql_db_list_tables: List all available tables
    - sql_db_query_checker: Validate SQL queries before execution

    Args:
        db: SQLDatabase instance
        llm: Language model for query checking

    Returns:
        SQLDatabaseToolkit instance with all tools
    """
    return SQLDatabaseToolkit(db=db, llm=llm)


def get_tools_list(toolkit: SQLDatabaseToolkit) -> list:
    """Extract list of tools from toolkit.

    Args:
        toolkit: SQLDatabaseToolkit instance

    Returns:
        List of available tools
    """
    return toolkit.get_tools()


def print_tools_info(tools: list) -> None:
    """Print information about available tools.

    Args:
        tools: List of tools from toolkit
    """
    print(f"\nAvailable SQL Tools ({len(tools)} total):")
    for tool in tools:
        print(f"\n  Tool: {tool.name}")
        print(f"  Description: {tool.description}")
