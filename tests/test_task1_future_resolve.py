import pytest


@pytest.mark.asyncio
async def test_future_resolves(event_loop, future_with_result):
    fut = future_with_result(42)
    assert await fut == 42