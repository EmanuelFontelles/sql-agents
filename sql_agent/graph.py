"""Agent Graph Assembly - Step 5 of SQL Agent Tutorial.

This module assembles the complete SQL agent workflow using LangGraph.
"""

from typing import Literal
from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import AIMessage

from sql_agent.nodes import (
    create_list_tables_node,
    create_get_schema_node,
    create_query_gen_node,
    create_query_tool_node,
)


def should_continue(state: MessagesState) -> Literal["execute_query", "end"]:
    """Determine whether to execute query or end.

    Args:
        state: Current conversation state

    Returns:
        Next node to execute: "execute_query" or "end"
    """
    last_message = state["messages"][-1]

    # If the last message has tool calls, execute them
    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "execute_query"

    # Otherwise, end the workflow
    return "end"


def create_sql_agent_graph(tools: list, llm):
    """Create the complete SQL agent workflow graph.

    The workflow follows these steps:
    1. List all available tables
    2. Get schema for relevant tables (LLM determines which)
    3. Generate SQL query based on user question
    4. Execute the query (if generated)
    5. Return results

    Args:
        tools: List of SQL tools from toolkit
        llm: Language model instance

    Returns:
        Compiled LangGraph application
    """
    # Create all nodes
    list_tables_node = create_list_tables_node(tools)
    get_schema_node = create_get_schema_node(tools, llm)
    query_gen_node = create_query_gen_node(llm)
    query_tool_node = create_query_tool_node(tools)

    # Build the state graph
    workflow = StateGraph(MessagesState)

    # Add nodes to the graph
    workflow.add_node("list_tables", list_tables_node)
    workflow.add_node("get_schema", get_schema_node)
    workflow.add_node("query_gen", query_gen_node)
    workflow.add_node("execute_query", query_tool_node)

    # Define the workflow edges
    workflow.add_edge(START, "list_tables")
    workflow.add_edge("list_tables", "get_schema")
    workflow.add_edge("get_schema", "query_gen")

    # Add conditional edge for query execution
    workflow.add_conditional_edges(
        "query_gen",
        should_continue,
        {
            "execute_query": "execute_query",
            "end": END,
        },
    )

    # After executing query, end the workflow
    workflow.add_edge("execute_query", END)

    # Compile and return the graph
    return workflow.compile()


def visualize_graph(graph):
    """Print a visualization of the agent graph structure.

    Args:
        graph: Compiled LangGraph application
    """
    try:
        # Try to get ASCII representation
        print("\nAgent Workflow Graph:")
        print("=" * 50)
        print("START -> list_tables -> get_schema -> query_gen")
        print("                                        |")
        print("                                        v")
        print("                               [should_continue?]")
        print("                                /              \\")
        print("                               /                \\")
        print("                    execute_query             END")
        print("                            |")
        print("                            v")
        print("                          END")
        print("=" * 50)
    except Exception as e:
        print(f"Could not visualize graph: {e}")
