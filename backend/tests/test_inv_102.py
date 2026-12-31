import asyncio

import httpx

from app import store
from app.main import app


def test_double_click_pays_only_once():
    store.reset()  # start with fresh data

    async def double_click():
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            url = "/invoices/1/approve"
            headers = {"X-User-Id": "ana"}
            # send two approvals at the same time
            await asyncio.gather(
                client.post(url, headers=headers),
                client.post(url, headers=headers),
            )

    asyncio.run(double_click())

    assert len(store.PAYMENTS) == 1