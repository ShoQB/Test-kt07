import pytest


@pytest.mark.asyncio
async def test_future_rejects(event_loop, future_with_exception):
    fut = future_with_exception(ValueError("something went wrong"))
    with pytest.raises(ValueError, match="something went wrong"):
        await fut