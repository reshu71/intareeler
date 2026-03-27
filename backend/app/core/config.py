from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    TELEGRAM_BOT_TOKEN: str = "your_bot_token"
    TELEGRAM_CHAT_ID: str = "your_chat_id"
    GCS_BUCKET_NAME: str = "reel-recall-storage"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Scraper config
    DOWNLOAD_PATH: str = "/app/tmp"
    COOKIE_PATH: str = "/app/scraper/cookies.txt"

    class Config:
        env_file = ".env"

settings = Settings()
