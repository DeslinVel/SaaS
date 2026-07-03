import json
from fastapi import Request

def extract_webhook_data(body: bytes):
    """Parse the incoming Meta webhook payload."""
    data = json.loads(body)
    
    # Navigate the deep nested structure
    entry = data["entry"][0]
    change = entry["changes"][0]
    value = change["value"]
    
    # Extract tenant identifier (phone_number_id)
    metadata = value.get("metadata", {})
    wa_phone_id = metadata.get("phone_number_id")
    
    # Extract the actual message
    messages = value.get("messages", [])
    if not messages:
        return None, None, None, None  # No message (e.g., status update)
    
    msg = messages[0]
    customer_phone = msg.get("from")
    msg_text = msg.get("text", {}).get("body")
    msg_id = msg.get("id")
    
    return wa_phone_id, customer_phone, msg_text, msg_id