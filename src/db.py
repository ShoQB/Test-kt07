from typing import Optional
import aiosqlite


CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
"""


async def add_user(db_path: str, name: str) -> Optional[str]:
    async with aiosqlite.connect(db_path) as db:
        await db.execute(CREATE_USERS_TABLE)
        await db.execute("INSERT INTO users (name) VALUES (?)", (name,))
        await db.commit()
        async with db.execute(
            "SELECT name FROM users WHERE name = ?", (name,)
        ) as cursor:
            row = await cursor.fetchone()
            return row[0] if row else None