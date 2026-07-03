import sys
from pathlib import Path

# Add the parent directory (/app) to Python's module search path
sys.path.insert(0, str(Path(__file__).parent.parent))

import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import AsyncSessionLocal
from app.models.tenant import Tenant
from app.models.user import User
from app.core.security import hash_password

async def add_tenant(company_name: str, wa_phone_id: str, email: str, password: str):
    async with AsyncSessionLocal() as session:
        # Create Tenant
        tenant = Tenant(
            tenant_id=company_name.lower().replace(" ", "_"),
            company_name=company_name,
            wa_phone_id=wa_phone_id,
            tier="starter",
            is_active=True
        )
        session.add(tenant)
        await session.flush()

        # Create Admin User
        user = User(
            tenant_id=tenant.id,
            email=email,
            password_hash=hash_password(password),
            full_name="Admin",
            role="TENANT_ADMIN",
            is_active=True
        )
        session.add(user)
        await session.commit()
        print(f"✅ Tenant '{company_name}' created with ID: {tenant.tenant_id}")
        print(f"✅ Admin user '{email}' created.")

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python admin_cli/admin.py <company_name> <wa_phone_id> <email> <password>")
        sys.exit(1)
    asyncio.run(add_tenant(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]))