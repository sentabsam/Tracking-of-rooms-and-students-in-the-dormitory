import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent / "dorm.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():

    if Path(DB_PATH).exists():
        return

    conn = get_connection()

    sql_path = (
        Path(__file__).parent
        / "schema.sql"
    )

    with open(
        sql_path,
        "r",
        encoding="utf-8"
    ) as file:

        sql_script = file.read()

    conn.executescript(sql_script)

    conn.commit()
    conn.close()

    print("База данных создана.")