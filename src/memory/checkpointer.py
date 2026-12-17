#python -m pip install -U langgraph-checkpoint-sqlite
import sqlite3
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver


# Create database directory
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

# SQLite database connection
DB_PATH = DATA_DIR / "checkpoints.sqlite"

connection = sqlite3.connect(
            str(DB_PATH),
            check_same_thread=False,
                )

# Create LangGraph Checkpointer
checkpointer = SqliteSaver(connection)

