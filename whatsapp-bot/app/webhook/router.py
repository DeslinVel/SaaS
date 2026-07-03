from fastapi import APIRouter, Request, Response, Query

router = APIRouter(tags=["webhook"])

@router.get("/webhook")
async def verify_webhook(
    hub_mode: str = Query(..., alias="hub.mode"),
    hub_verify_token: str = Query(..., alias="hub.verify_token"),
    hub_challenge: str = Query(..., alias="hub.challenge")
):
    if hub_mode == "subscribe" and hub_verify_token == "ReplyPilotSecureToken2024":
        return Response(content=hub_challenge, media_type="text/plain")
    return Response(status_code=403)

@router.post("/webhook")
async def webhook(request: Request):
    return {"status": "received"}