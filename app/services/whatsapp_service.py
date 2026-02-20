import httpx
from app.config.settings import settings
import logging

logger = logging.getLogger(__name__)

class WhatsappService:
    BASE_URL = "https://graph.facebook.com/v19.0"

    def __init__(self):
        self.headers = {
            "Authorization": f"Bearer {settings.ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

    async def send_text(self, to: str, text: str):
        url = f"{self.BASE_URL}/{settings.PHONE_NUMBER_ID}/messages"
        logger.info(f"About to send text: {text}, to: {url}")
        # payload = {
        #     "messaging_product": "whatsapp",
        #     "to": to,
        #     "type": "text",
        #     "text": {"body": text}
        # }
        # async with httpx.AsyncClient() as client:
        #     response = await client.post(url, json=payload, headers=self.headers)
        #     # Log response via logging later
        #     if response.status_code != 200:
        #         print(f"Error sending message: {response.text}")

    async def send_template(self, to: str, template_name: str, language_code: str = "en_US"):
        url = f"{self.BASE_URL}/{settings.PHONE_NUMBER_ID}/messages"
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "template",
            "template": {
                "name": template_name,
                "language": {"code": language_code}
            }
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload, headers=self.headers)
            if response.status_code != 200:
                print(f"Error sending template: {response.text}")

whatsapp_service = WhatsappService()
