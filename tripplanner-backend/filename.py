# test_connections.py
from config import DATABASE_URL, REDIS_URL
from sqlalchemy import create_engine
import redis

# Test MySQL
engine = create_engine(DATABASE_URL)
with engine.connect() as conn:
    result = conn.execute("SELECT 1")
    print("MySQL OK:", result.scalar())

# Test Redis
r = redis.Redis.from_url(REDIS_URL)
r.set("testkey", "hello")
print("Redis OK:", r.get("testkey"))
