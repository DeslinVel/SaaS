from fastapi import FastAPI
from app.core.database import engine
from app.core.base_model import Base
from app.auth import router as auth_router
from app.webhook import router as webhook_router  # ✅ ADDED
from app.middleware.tenant_context import TenantContextMiddleware

app = FastAPI(title="WhatsApp Bot", version="0.1.0")

app.add_middleware(TenantContextMiddleware)

# Include Routers
app.include_router(auth_router)
app.include_router(webhook_router)  # ✅ ADDED

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "whatsapp-bot"}

@app.get("/")
async def root():
    return {"message": "WhatsApp Bot API running"}