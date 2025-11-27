"""SQL Agent Main Interface - Step 6 of SQL Agent Tutorial.

This module provides the main SQLAgent class for easy interaction.
"""

from typing import Literal
from pathlib import Path
from langchain_community.utilities import SQLDatabase

from sql_agent.config import get_llm, LLMProvider
from sql_agent.database import get_sql_database
from sql_agent.tools import get_sql_toolkit, get_tools_list
from sql_agent.graph import create_sql_agent_graph


class SQLAgent:
    """SQL Agent for natural language database queries.

    This agent uses LangChain and LangGraph to:
    1. Understand natural language questions
    2. Inspect database schema
    3. Generate appropriate SQL SELECT queries
    4. Execute queries and return results

    Example:
        >>> agent = SQLAgent(provider="openai")
        >>> result = agent.query("Show me the top 5 albums by artist name")
        >>> print(result)
    """

    def __init__(
        self,
        provider: LLMProvider = "openai",
        model: str | None = None,
        db_path: Path | str | None = None,
    ):
        """Initialize the SQL Agent.

        Args:
            provider: LLM provider ("openai" or "anthropic")
            model: Optional specific model name
            db_path: Optional path to SQLite database. If None, uses Chinook database.
        """
        # Initialize LLM
        self.llm = get_llm(provider=provider, model=model)
        self.provider = provider

        # Initialize database
        self.db = get_sql_database(db_path)

        # Create SQL toolkit and tools
        self.toolkit = get_sql_toolkit(self.db, self.llm)
        self.tools = get_tools_list(self.toolkit)

        # Create and compile the agent graph
        self.graph = create_sql_agent_graph(self.tools, self.llm)

    def query(self, question: str) -> str:
        """Query the database using natural language.

        Args:
            question: Natural language question about the database

        Returns:
            String containing the query results or explanation

        Example:
            >>> agent.query("How many customers are there?")
            'There are 59 customers in the database.'
        """
        # Prepare the initial state
        state = {"messages": [{"role": "user", "content": question}]}

        # Run the agent graph
        result = self.graph.invoke(state)

        # Extract the final message
        final_message = result["messages"][-1]

        # Return the content
        if hasattr(final_message, "content"):
            return final_message.content
        else:
            return str(final_message)

    def get_tables(self) -> list[str]:
        """Get list of all tables in the database.

        Returns:
            List of table names
        """
        return self.db.get_usable_table_names()

    def get_table_info(self, table_name: str) -> str:
        """Get schema information for a specific table.

        Args:
            table_name: Name of the table

        Returns:
            String containing table schema information
        """
        return self.db.get_table_info([table_name])

    def __repr__(self) -> str:
        """String representation of the agent."""
        tables_count = len(self.get_tables())
        return (
            f"SQLAgent(provider='{self.provider}', "
            f"tables={tables_count}, "
            f"db={self.db._engine.url})"
        )
