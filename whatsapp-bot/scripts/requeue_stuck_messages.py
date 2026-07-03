import asyncio
from datetime import datetime, timedelta
from sqlalchemy import select, update
from app.core.database import AsyncSessionLocal
from app.models.message import Message
from app.queues.producer import enqueue_message

async def requeue_stuck_messages():
    """Re-queue messages stuck in RECEIVED for > 2 minutes (Redis failure recovery)."""
    async with AsyncSessionLocal() as session:
        cutoff = datetime.utcnow() - timedelta(minutes=2)
        query = select(Message).where(
            Message.status == "RECEIVED",
            Message.created_at < cutoff
        )
        result = await session.execute(query)
        stuck = result.scalars().all()
        
        for msg in stuck:
            await enqueue_message(str(msg.id))
            print(f"🔄 Requeued message {msg.id} (stuck for > 2 minutes)")

if __name__ == "__main__":
    asyncio.run(requeue_stuck_messages())