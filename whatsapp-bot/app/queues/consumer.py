import asyncio
from app.core.redis_client import redis_client
from app.workers.message_processor import process_message

async def consume_queue():
    """Background worker: listens to Redis and processes jobs."""
    while True:
        # BLPOP blocks until a message arrives
        result = await redis_client.blpop("whatsapp:queue", timeout=5)
        if result:
            _, message_id = result
            await process_message(message_id.decode())
        await asyncio.sleep(0.1)