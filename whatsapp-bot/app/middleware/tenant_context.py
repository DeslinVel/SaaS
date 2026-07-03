from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.database import AsyncSessionLocal
from app.models.tenant import Tenant
from sqlalchemy import select

class TenantContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Default tenant for public routes (e.g., health, login)
        request.state.tenant_id = None

        # Check if JWT is present (will be set by dependency, but we can also infer from path)
        # For simplicity in Phase 1, we just pass through. Dependencies will enforce tenant.
        response = await call_next(request)
        return response