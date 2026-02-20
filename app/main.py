from fastapi import FastAPI
from app.webhook.controller import router as webhook_router
from app.config.settings import settings
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="WhatsApp Webhook Engine")

app.include_router(webhook_router)

@app.get("/")
async def root():
    return {"message": "WhatsApp Webhook Engine Running"}
