local count = redis.call('INCR', KEYS[1])
local ttl = redis.call('TTL', KEYS[1])

if ttl == -1 then
    redis.call('EXPIRE', KEYS[1], tonumber(ARGV[2]))
    ttl = tonumber(ARGV[2])
end

local allowed = 1
if count > tonumber(ARGV[1]) then
    allowed = 0
end

return {allowed, count, ttl}
