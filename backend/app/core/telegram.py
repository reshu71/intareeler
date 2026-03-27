import httpx
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class TelegramBot:
    def __init__(self):
        self.token = settings.TELEGRAM_BOT_TOKEN
        self.chat_id = settings.TELEGRAM_CHAT_ID
        self.base_url = f"https://api.telegram.org/bot{self.token}"

    async def send_message(self, text, chat_id=None):
        url = f"{self.base_url}/sendMessage"
        target_id = chat_id or self.chat_id
        payload = {"chat_id": target_id, "text": text}
        try:
            async with httpx.AsyncClient() as client:
                await client.post(url, json=payload)
        except Exception as e:
            logger.error(f"Error sending Telegram message: {e}")

    async def send_document(self, file_path, caption=None, chat_id=None):
        url = f"{self.base_url}/sendDocument"
        target_id = chat_id or self.chat_id
        try:
            async with httpx.AsyncClient() as client:
                with open(file_path, "rb") as f:
                    files = {"document": f}
                    data = {"chat_id": target_id}
                    if caption:
                        data["caption"] = caption
                    await client.post(url, data=data, files=files)
            logger.info(f"PDF sent to Telegram successfully.")
        except Exception as e:
            logger.error(f"Error sending Telegram document: {e}")

    def send_document_sync(self, file_path, caption=None, chat_id=None):
        """
        Synchronous version for use in Celery tasks.
        """
        import requests
        url = f"{self.base_url}/sendDocument"
        target_id = chat_id or self.chat_id
        try:
            with open(file_path, "rb") as f:
                files = {"document": f}
                data = {"chat_id": target_id}
                if caption:
                    data["caption"] = caption
                response = requests.post(url, data=data, files=files)
                response.raise_for_status()
            logger.info(f"PDF sent to Telegram successfully (sync) to {target_id}.")
        except Exception as e:
            logger.error(f"Error sending Telegram document (sync): {e}")
