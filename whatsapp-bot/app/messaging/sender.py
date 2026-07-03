import httpx
from app.core.config import settings

async def send_text(wa_phone_id: str, to: str, text: str) -> dict:
    """
    Send a text message via WhatsApp Cloud API.
    """
    url = f"https://graph.facebook.com/v18.0/{wa_phone_id}/messages"
    
    headers = {
        "Authorization": f"Bearer {settings.META_ACCESS_TOKEN}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "text",
        "text": {"body": text}
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()