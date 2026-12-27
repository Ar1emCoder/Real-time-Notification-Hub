import redis

r = redis.Redis(host="localhost", port=6379, db=0)

with open("rate_limiter/lua/rate_limit.lua") as f:
    lua_script = f.read()

script = r.register_script(lua_script)

for i in range(3):
    result = script(keys=["my_counter"], args=[10])
    print(f"Вызов {i + 1}: счётчик = {result}")

ttl = r.ttl("my_counter")
print(f"TTl ключа my_counter: {ttl} секунд")

r.delete("my_counter")
