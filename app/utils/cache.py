
import redis, os

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

def get_cache(key):
    return redis_client.get(key)

def set_cache(key, value, ttl=120):
    redis_client.setex(key, ttl, value)
