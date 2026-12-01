import pytest
from src.db import add_user


@pytest.mark.asyncio
async def test_add_record(event_loop, sqlite_db):
    result = await add_user(sqlite_db, "Alice")
    assert result == "Alice"