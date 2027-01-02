import pytest

from rate_limiter.redis_rate_limit import LuaRateLimiter


@pytest.fixture
def limiter(redis_client):
    return LuaRateLimiter(redis_client)


def test_allow_first_request(limiter):
    allowed, count, ttl = limiter.allow("user:1", limit=3, ttl=300)
    assert allowed is True
    assert count == 1
    assert ttl > 0


def test_deny_after_limit(limiter):
    for _ in range(3):
        allowed, _, _ = limiter.allow("user:2", limit=3, ttl=300)
        assert allowed is True

    allowed, count, _ = limiter.allow("user:2", limit=3, ttl=300)
    assert allowed is False
    assert count == 4
