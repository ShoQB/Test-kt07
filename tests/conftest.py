import pytest
import aiosqlite
from src.futures import make_future_with_result, make_future_with_exception


@pytest.fixture
def future_with_result():
    def make(value, delay=0.01):
        return make_future_with_result(value, delay=delay)
    return make


@pytest.fixture
def future_with_exception():
    def make(exc, delay=0.01):
        return make_future_with_exception(exc, delay=delay)
    return make


@pytest.fixture
async def sqlite_db(tmp_path):
    db_path = tmp_path / "test.db"
    async with aiosqlite.connect(db_path) as db:
        await db.execute(
            "CREATE TABLE IF NOT EXISTS users "
            "(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE)"
        )
        await db.commit()
    return str(db_path)