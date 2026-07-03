import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.message import Message
from app.models.conversation import Conversation
from app.models.customer import Customer
from app.queues.producer import enqueue_message
from app.core.database import AsyncSessionLocal

async def dispatch_message(wa_phone_id: str, customer_phone: str, msg_text: str, meta_msg_id: str):
    """Save to PostgreSQL and push to Redis."""
    async with AsyncSessionLocal() as session:
        # 1. Find tenant (if not found, we silently ignore or log)
        # For Phase 2, we assume tenant exists. We'll query by wa_phone_id.
        from app.models.tenant import Tenant
        tenant = await session.execute(
            select(Tenant).where(Tenant.wa_phone_id == wa_phone_id)
        )
        tenant = tenant.scalar_one_or_none()
        if not tenant:
            return  # Ignore messages from unknown tenants
        
        # 2. Get or create Customer
        customer = await session.execute(
            select(Customer).where(
                Customer.tenant_id == tenant.id,
                Customer.phone_number == customer_phone
            )
        )
        customer = customer.scalar_one_or_none()
        if not customer:
            customer = Customer(
                tenant_id=tenant.id,
                phone_number=customer_phone
            )
            session.add(customer)
            await session.flush()
        
        # 3. Get or create Conversation (simplified for Phase 2)
        conv = await session.execute(
            select(Conversation).where(
                Conversation.tenant_id == tenant.id,
                Conversation.customer_id == customer.id
            ).order_by(Conversation.started_at.desc()).limit(1)
        )
        conv = conv.scalar_one_or_none()
        if not conv:
            conv = Conversation(
                tenant_id=tenant.id,
                customer_id=customer.id
            )
            session.add(conv)
            await session.flush()
        
        # 4. Save the incoming message (status = RECEIVED)
        message = Message(
            tenant_id=tenant.id,
            conversation_id=conv.id,
            direction="incoming",
            content=msg_text,
            meta_message_id=meta_msg_id,
            status="RECEIVED"
        )
        session.add(message)
        await session.commit()
        
        # 5. Push to Redis queue
        await enqueue_message(str(message.id))