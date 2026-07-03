from sqlalchemy import select
from app.core.database import AsyncSessionLocal
from app.models.message import Message
from app.models.tenant import Tenant
from app.messaging.sender import send_text

async def process_message(message_id: str):
    """Process a single message: update status, generate reply, send."""
    async with AsyncSessionLocal() as session:
        # 1. Fetch and lock (atomic status update to PROCESSING)
        msg = await session.get(Message, message_id)
        if not msg or msg.status != "RECEIVED":
            return  # Already processed or invalid
        
        # 2. Update status to PROCESSING
        msg.status = "PROCESSING"
        await session.commit()
        
        try:
            # 3. Generate a simple reply (Phase 2: Echo)
            reply_text = f"Echo: {msg.content}"
            
            # 4. Fetch tenant to get wa_phone_id
            tenant = await session.get(Tenant, msg.tenant_id)
            
            # 5. Send reply via WhatsApp
            await send_text(tenant.wa_phone_id, msg.customer_phone, reply_text)
            
            # 6. Update status to COMPLETED
            msg.status = "COMPLETED"
            await session.commit()
            
        except Exception as e:
            # 7. On error, mark as FAILED
            msg.status = "FAILED"
            await session.commit()
            print(f"❌ Error processing message {message_id}: {e}")