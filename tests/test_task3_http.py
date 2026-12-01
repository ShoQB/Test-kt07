import pytest
from aiohttp import web
from src.http_client import fetch_json


@pytest.mark.asyncio
async def test_http_request(event_loop):
    async def handler(request):
        return web.json_response({"url": str(request.url), "ok": True})

    app = web.Application()
    app.router.add_get("/get", handler)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 0)
    await site.start()
    port = site._server.sockets[0].getsockname()[1]
    url = f"http://127.0.0.1:{port}/get"

    try:
        status, data = await fetch_json(url)
        assert status == 200
        assert data["url"] == url
        assert data["ok"] is True
    finally:
        await runner.cleanup()