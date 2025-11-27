"""Agent Nodes - Step 4 of SQL Agent Tutorial.

This module defines the nodes for the agent workflow:
- List tables node
- Get schema node
- Query generation node
- Query execution node
"""

from typing import Annotated
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode


def create_list_tables_node(tools: list):
    """Create a node that lists available database tables.

    This node automatically calls the list_tables tool.

    Args:
        tools: List of tools from SQLDatabaseToolkit

    Returns:
        Node function that lists tables
    """
    # Find the list_tables tool
    list_tables_tool = next(tool for tool in tools if tool.name == "sql_db_list_tables")

    def list_tables_node(state: MessagesState):
        """List all available database tables."""
        # Create a tool call to list tables
        tool_call_id = "list_tables_call"
        result = list_tables_tool.invoke("")

        # Return as a tool message
        return {
            "messages": [
                ToolMessage(
                    content=result,
                    tool_call_id=tool_call_id,
                    name=list_tables_tool.name,
                )
            ]
        }

    return list_tables_node


def create_get_schema_node(tools: list, llm):
    """Create a node that retrieves schema for relevant tables.

    This node uses the LLM to determine which tables are relevant,
    then fetches their schema information.

    Args:
        tools: List of tools from SQLDatabaseToolkit
        llm: Language model instance

    Returns:
        Node function that gets schema
    """
    # Find the schema tool
    schema_tool = next(tool for tool in tools if tool.name == "sql_db_schema")

    def get_schema_node(state: MessagesState):
        """Get schema for relevant tables."""
        # Bind the schema tool to the LLM
        llm_with_tools = llm.bind_tools([schema_tool])

        # Invoke LLM to determine which tables to query
        response = llm_with_tools.invoke(state["messages"])

        # If LLM wants to call the tool, execute it
        if response.tool_calls:
            tool_call = response.tool_calls[0]
            result = schema_tool.invoke(tool_call["args"])

            return {
                "messages": [
                    response,
                    ToolMessage(
                        content=result,
                        tool_call_id=response.tool_calls[0]["id"],
                        name=schema_tool.name,
                    ),
                ]
            }

        return {"messages": [response]}

    return get_schema_node


def create_query_gen_node(llm):
    """Create a node that generates SQL queries.

    This node uses the LLM to generate SELECT queries based on the
    user's question and the database schema.

    Args:
        llm: Language model instance

    Returns:
        Node function that generates queries
    """
    # Query generation prompt
    query_gen_system = """You are a SQL expert. Given a user question and database schema,
write a syntactically correct SQLite SELECT query.

IMPORTANT RULES:
- Only generate SELECT queries (no INSERT, UPDATE, DELETE, DROP, etc.)
- Use proper SQLite syntax
- Include appropriate WHERE clauses, JOINs, and aggregations as needed
- Limit results to 10 rows unless the user specifies otherwise
- Return only the SQL query, no explanations

If you cannot generate a safe SELECT query, explain why."""

    def query_gen_node(state: MessagesState):
        """Generate SQL query based on user question."""
        # Add system message for query generation
        messages = [
            {"role": "system", "content": query_gen_system},
            *state["messages"],
        ]

        response = llm.invoke(messages)
        return {"messages": [response]}

    return query_gen_node


def create_query_tool_node(tools: list):
    """Create a node that executes SQL queries.

    This uses LangGraph's ToolNode to execute the query tool.

    Args:
        tools: List of tools from SQLDatabaseToolkit

    Returns:
        ToolNode configured for query execution
    """
    # Filter to only include the query execution tool
    query_tool = [tool for tool in tools if tool.name == "sql_db_query"]
    return ToolNode(query_tool)
