import asyncio

import pytest
import redis.asyncio as aioredis

from rate_limiter.redis_rate_limit import allow


@pytest.mark.integration
@pytest.mark.asyncio
async def test_lua_rate_limit_concurrency():
    client = aioredis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

    key = "test_concurrency"
    limit = 10
    window = 60

    await client.delete(key)  # очищаем ключ перед тестом

    async def make_request():
        return await allow(client, key, limit, window)

    result = await asyncio.gather(*[make_request() for _ in range(50)])

    allowed = sum(1 for r in result if r)
    denied = sum(1 for r in result if not r)

    assert allowed == limit, f"Ожидали {limit} разрешённых, получили {allowed}"
    assert denied == 40, f"Ожидали 40 отклонённых, получили {denied}"

    ttl = await client.ttl(key)
    assert ttl > 0, "У ключа должен быть TTL после Lua-скрипта"

    await client.delete(key)
