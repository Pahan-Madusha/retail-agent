from fastapi import APIRouter, Request, Response, Query, BackgroundTasks
from app.config.settings import settings
import logging
import httpx
from app.core.message_router import message_router

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/webhook")
async def verify_webhook(
    mode: str = Query(..., alias="hub.mode"),
    challenge: str = Query(..., alias="hub.challenge"),
    verify_token: str = Query(..., alias="hub.verify_token")
):
    if mode == "subscribe" and verify_token == settings.VERIFY_TOKEN:
        logger.info("Webhook verified successfully.")
        return Response(content=challenge, media_type="text/plain")
    
    logger.warning("Webhook verification failed.")
    return Response(content="Verification failed", status_code=403)

@router.post("/webhook")
async def receive_webhook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    logger.info(f"Received payload: {payload}")
    
    # Extract relevant info
    
    field = payload.get("field")
    value = payload.get("value")
    if "messages" in field:
        for message in value["messages"]:
            from_number = message["from"]
            message_type = message["type"]
            
            if message_type == "text":
                text_body = message["text"]["body"]
                logger.info(f"Type text processing: {payload}")
                background_tasks.add_task(
                    message_router.route_message,
                    from_number,
                    text_body,
                    "text"
                )
            elif message_type == "image":
                image_id = message["image"]["id"]
                # Need to download image using ID.
                # For now, just pass ID as placeholder.
                background_tasks.add_task(
                    message_router.route_message,
                    from_number,
                    image_id,
                    "image"
                )
    
    return {"status": "received"}
