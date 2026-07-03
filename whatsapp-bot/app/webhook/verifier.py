import hmac
import hashlib
from fastapi import HTTPException, Request
from app.core.config import settings

async def verify_meta_signature(request: Request):
    """Verify that the request came from Meta (WhatsApp)."""
    body = await request.body()
    signature = request.headers.get("X-Hub-Signature-256")
    
    if not signature:
        raise HTTPException(403, "Missing X-Hub-Signature-256 header")
    
    # Compute expected signature using your app secret
    expected = hmac.new(
        settings.META_APP_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()
    
    if not hmac.compare_digest(signature, expected):
        raise HTTPException(403, "Invalid signature")
    
    return body