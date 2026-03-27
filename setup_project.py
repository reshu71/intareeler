import os
import sys

def get_input(prompt, default=None):
    val = input(f"{prompt} [{default}]: " if default else f"{prompt}: ")
    return val or default

def main():
    print("--- ReelRecall Project Setup ---")
    
    # 1. Environment Variables
    gemini_key = get_input("Enter your Gemini API Key")
    tg_token = get_input("Enter your Telegram Bot Token")
    tg_chat_id = get_input("Enter your Telegram Chat ID")
    
    env_content = f"""GEMINI_API_KEY={gemini_key}
TELEGRAM_BOT_TOKEN={tg_token}
TELEGRAM_CHAT_ID={tg_chat_id}
GCS_BUCKET_NAME=reel-recall-storage-demo
"""
    
    with open("backend/.env", "w") as f:
        f.write(env_content)
    print("\n[OK] backend/.env created.")

    # 2. Cookies Check
    if not os.path.exists("backend/scraper/cookies.txt") or os.path.getsize("backend/scraper/cookies.txt") == 0:
        print("\n[WARNING] backend/scraper/cookies.txt is empty!")
        print("Please follow backend/scraper/cookies_instructions.txt before running the scraper.")
    else:
        print("\n[OK] cookies.txt detected.")

    # 3. Docker Compose Instructions
    print("\nNext Steps:")
    print("1. cd infra && docker-compose up --build -d")
    print("2. Navigate to 'mobile' and run 'flutter run' to start the app.")
    print("3. Check 'README.md' for Cloudflare Tunnel setup if you are running in the cloud.")

if __name__ == "__main__":
    main()
