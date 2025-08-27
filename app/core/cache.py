import redis
from typing import Optional, Any
import json
from app.core.config import settings

redis_client = None

try:
    redis_client = redis.from_url(settings.redis_url, decode_responses=True)
except Exception:
    print("Redis not available, caching disabled")

class Cache:
    @staticmethod
    async def get(key: str) -> Optional[Any]:
        if not redis_client:
            return None
        try:
            value = redis_client.get(key)
            if value:
                return json.loads(value)
        except Exception:
            pass
        return None

    @staticmethod
    async def set(key: str, value: Any, expire: int = 300) -> bool:
        if not redis_client:
            return False
        try:
            redis_client.setex(key, expire, json.dumps(value, default=str))
            return True
        except Exception:
            return False

    @staticmethod
    async def delete(key: str) -> bool:
        if not redis_client:
            return False
        try:
            redis_client.delete(key)
            return True
        except Exception:
            return False

cache = Cache()