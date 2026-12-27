from pathlib import Path

import redis.asyncio as aioredis

LUA_SCRIPT_PATH = Path(__file__).parent / "lua" / "rate_limit.lua"
with open(LUA_SCRIPT_PATH) as f:
    LUA = f.read()


async def allow(client: aioredis.Redis, key: str, limit: int, window: int) -> bool:
    script = client.register_script(LUA)
    result = await script(keys=[key], args=[window])

    return result <= limit
