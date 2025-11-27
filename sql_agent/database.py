"""Database Setup - Step 2 of SQL Agent Tutorial.

This module handles SQLite database configuration using the Chinook sample database.
"""

import os
from pathlib import Path
from urllib.request import urlretrieve
from langchain_community.utilities import SQLDatabase


def get_chinook_db_path() -> Path:
    """Get the path to the Chinook database, downloading if necessary.

    Returns:
        Path to the Chinook SQLite database file
    """
    # Get the project root directory (parent of sql_agent package)
    project_root = Path(__file__).parent.parent
    data_dir = project_root / "data"
    data_dir.mkdir(exist_ok=True)

    db_path = data_dir / "Chinook.db"

    # Download database if it doesn't exist
    if not db_path.exists():
        print(f"Downloading Chinook database to {db_path}...")
        url = "https://github.com/lerocha/chinook-database/raw/master/ChinookDatabase/DataSources/Chinook_Sqlite.sqlite"
        urlretrieve(url, db_path)
        print("Download complete!")

    return db_path


def get_sql_database(db_path: Path | str | None = None) -> SQLDatabase:
    """Get SQLDatabase wrapper for the Chinook database.

    Args:
        db_path: Optional path to database file. If None, uses Chinook database.

    Returns:
        SQLDatabase wrapper instance

    Example:
        >>> db = get_sql_database()
        >>> print(db.get_usable_table_names())
        ['Album', 'Artist', 'Customer', ...]
    """
    if db_path is None:
        db_path = get_chinook_db_path()

    db_uri = f"sqlite:///{db_path}"
    return SQLDatabase.from_uri(db_uri)


def verify_database(db: SQLDatabase) -> None:
    """Verify database connection and print available tables.

    Args:
        db: SQLDatabase instance to verify
    """
    print("Connected to database successfully!")
    print(f"\nAvailable tables ({len(db.get_usable_table_names())} total):")
    for table in db.get_usable_table_names():
        print(f"  - {table}")
