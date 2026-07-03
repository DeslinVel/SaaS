import json
from app.core.redis_client import redis_client

async def enqueue_message(message_id: str):
    """Push a message ID to the Redis queue."""
    await redis_client.lpush("whatsapp:queue", message_id)