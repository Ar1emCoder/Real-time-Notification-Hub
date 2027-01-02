from pathlib import Path

import redis
import redis.asyncio as aioredis


class LuaRateLimiter:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        lua_script = Path(__file__).parent / "lua" / "rate_limit.lua"
        self.script = self.redis.register_script(lua_script.read_text())

    def allow(self, key: str, limit: int = 5, ttl: int = 300) -> tuple[bool, int, int]:
        result = self.script(keys=[key], args=[limit, ttl])
        allowed, count, remaining_ttl = result
        return bool(allowed), int(count), int(remaining_ttl)


# LUA_SCRIPT_PATH = Path(__file__).parent / "lua" / "rate_limit.lua"
# with open(LUA_SCRIPT_PATH) as f:
#     LUA = f.read()
#
#
# async def allow(client: aioredis.Redis, key: str, limit: int, window: int) -> bool:
#     script = client.register_script(LUA)
#     result = await script(keys=[key], args=[window])
#
#     return result <= limit
