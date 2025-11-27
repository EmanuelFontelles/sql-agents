# SQL Agent with LangChain and LangGraph

A custom SQL agent implementation using LangChain and LangGraph that converts natural language questions into SQL queries and executes them safely.

## Overview

This project provides:
- 📦 **sql_agent package**: A reusable Python package for building SQL agents
- 📓 **Tutorial notebooks**: Step-by-step guides following the official LangChain documentation
- 🎯 **Sample database**: Chinook database for testing and learning

## Features

- ✅ Natural language to SQL query conversion
- ✅ Automatic database schema inspection
- ✅ Query validation and safety checks
- ✅ Support for multiple LLM providers (OpenAI, Anthropic)
- ✅ Human-in-the-loop query approval
- ✅ Comprehensive tutorial notebooks

## Project Structure

```
sql-agents/
├── sql_agent/                      # Main package
│   ├── __init__.py
│   ├── config.py                   # LLM configuration
│   ├── database.py                 # Database setup
│   ├── tools.py                    # SQL toolkit integration
│   ├── nodes.py                    # Agent workflow nodes
│   ├── graph.py                    # LangGraph assembly
│   └── agent.py                    # Main SQLAgent class
├── tutorials/                      # Tutorial notebooks
│   ├── 00_quickstart.ipynb         # Quick start guide
│   ├── 01_llm_setup.ipynb          # LLM configuration
│   ├── 02_database_setup.ipynb     # Database setup
│   ├── 03_tools_integration.ipynb  # SQL tools
│   ├── 04_nodes_design.ipynb       # Workflow nodes
│   └── langchain_sql_agent_tutorial.ipynb  # Official tutorial implementation
├── data/                           # Database files (auto-downloaded)
├── pyproject.toml                  # Project dependencies
├── .env.example                    # Environment variables template
└── README.md                       # This file
```

## Installation

### Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager

### Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd sql-agents
   ```

2. **Install dependencies using uv:**
   ```bash
   uv sync
   ```

3. **Install the package in editable mode:**
   ```bash
   uv pip install -e .
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

## Quick Start

### Using the SQLAgent Class

```python
from sql_agent import SQLAgent

# Create agent with OpenAI
agent = SQLAgent(provider="openai")

# Or use Anthropic Claude
# agent = SQLAgent(provider="anthropic")

# Ask questions in natural language
result = agent.query("Show me the top 5 artists with the most albums")
print(result)

# Get available tables
tables = agent.get_tables()
print(f"Available tables: {tables}")

# Get schema for a specific table
schema = agent.get_table_info("Artist")
print(schema)
```

### Running Tutorial Notebooks

Launch Jupyter to explore the tutorials:

```bash
uv run jupyter notebook tutorials/
```

Recommended order:
1. **00_quickstart.ipynb** - See the agent in action
2. **langchain_sql_agent_tutorial.ipynb** - Follow the official LangChain tutorial
3. **01_llm_setup.ipynb** through **04_nodes_design.ipynb** - Deep dive into each component

## Tutorials

### 00_quickstart.ipynb
Quick introduction to the SQL Agent with practical examples.

### langchain_sql_agent_tutorial.ipynb
**⭐ Main Tutorial** - Follows the exact implementation from the [official LangChain documentation](https://docs.langchain.com/oss/python/langgraph/sql-agent):
- Database setup with Chinook sample data
- Tool integration
- Node definitions
- Graph assembly
- Basic and human-in-the-loop implementations

### Detailed Step-by-Step Tutorials
- **01_llm_setup.ipynb**: Configure OpenAI and Anthropic LLMs
- **02_database_setup.ipynb**: Set up database connections
- **03_tools_integration.ipynb**: Understand SQL toolkit
- **04_nodes_design.ipynb**: Learn about workflow nodes

## Configuration

### Environment Variables

Create a `.env` file with your API keys:

```bash
# Required: Choose one or both
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

### LLM Provider Selection

```python
# OpenAI (default: gpt-4o-mini)
agent = SQLAgent(provider="openai")
agent = SQLAgent(provider="openai", model="gpt-4o")

# Anthropic (default: claude-3-5-sonnet-20241022)
agent = SQLAgent(provider="anthropic")
agent = SQLAgent(provider="anthropic", model="claude-3-opus-20240229")
```

### Custom Database

```python
# Use your own SQLite database
agent = SQLAgent(
    provider="openai",
    db_path="/path/to/your/database.db"
)
```

## Sample Queries

```python
from sql_agent import SQLAgent

agent = SQLAgent(provider="openai")

# Simple queries
agent.query("How many artists are in the database?")
agent.query("Show me 5 albums")

# Complex queries
agent.query("What are the top 5 albums with the most tracks?")
agent.query("Which genre has the longest average track duration?")
agent.query("List customers by country, showing only countries with more than 5 customers")

# Aggregations
agent.query("What is the total revenue from all invoices?")
agent.query("Show me the average invoice amount by country")
```

## Safety Features

The agent includes multiple safety layers:

1. **SELECT-only queries**: Prevents INSERT, UPDATE, DELETE, DROP operations
2. **Query validation**: LLM double-checks queries for common mistakes
3. **Schema-based generation**: Only queries tables that exist
4. **Result limiting**: Automatically limits results to prevent large data dumps
5. **Human-in-the-loop**: Optional approval step before query execution

## Dependencies

Core dependencies:
- `langgraph` - State graph framework
- `langchain` - LLM framework
- `langchain-community` - SQL toolkit
- `langchain-openai` - OpenAI integration
- `langchain-anthropic` - Anthropic integration
- `sqlalchemy` - Database interface
- `python-dotenv` - Environment management
- `jupyter` - Notebook environment

## Architecture

The agent follows a multi-step workflow:

```
User Question
    ↓
List Tables (get available tables)
    ↓
Get Schema (retrieve relevant table schemas)
    ↓
Generate Query (create SQL from natural language)
    ↓
[Optional: Check Query for errors]
    ↓
Execute Query (run SELECT statement)
    ↓
Format Response (return results)
```

## Development

### Running Tests

```bash
# Add your tests in tests/ folder
uv run pytest
```

### Package Structure

The `sql_agent` package is modular:
- **config.py**: LLM provider configuration
- **database.py**: Database connection and utilities
- **tools.py**: SQL toolkit wrapper
- **nodes.py**: Individual workflow nodes
- **graph.py**: LangGraph state machine
- **agent.py**: High-level agent interface

## Troubleshooting

### Import Error: No module named 'sql_agent'

Make sure the package is installed in editable mode:
```bash
uv pip install -e .
```

### API Key Not Found

Check that your `.env` file exists and contains valid API keys:
```bash
cat .env
```

Load environment variables in your code:
```python
from dotenv import load_dotenv
load_dotenv()
```

### Database Download Issues

If the Chinook database fails to download automatically, download it manually:
```bash
wget https://storage.googleapis.com/benchmarks-artifacts/chinook/Chinook.db -O data/Chinook.db
```

## Resources

- [LangChain SQL Agent Documentation](https://docs.langchain.com/oss/python/langgraph/sql-agent)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [Chinook Database](https://github.com/lerocha/chinook-database)

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
