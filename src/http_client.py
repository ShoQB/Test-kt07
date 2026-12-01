from typing import Any, Dict, Tuple
import aiohttp


async def fetch_json(url: str, timeout: float = 10.0) -> Tuple[int, Dict[str, Any]]:
    client_timeout = aiohttp.ClientTimeout(total=timeout)
    async with aiohttp.ClientSession(timeout=client_timeout) as session:
        async with session.get(url) as response:
            return response.status, await response.json()