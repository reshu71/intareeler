# ReelRecall - Setup Guide

ReelRecall is now ready for deployment. Follow these steps to get your "Ephemeral to Essential" pipeline running.

## 1. Backend Setup (Core)
1. **Navigate to backend**: `cd backend`
2. **Create .env**: Copy `.env.example` to `.env` and fill in:
   - `GEMINI_API_KEY` (from Google AI Studio)
   - `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID` (from @BotFather)
3. **Cookies**: Follow `scraper/cookies_instructions.txt` to provide `cookies.txt`. This is **CRITICAL** to avoid Instagram bans.

## 2. Infrastructure (Docker)
1. **Launch Stack**: `cd infra && docker-compose up --build -d`
2. This starts:
   - **FastAPI**: The brain of the operation.
   - **Redis**: The message broker.
   - **Celery Worker**: The scraper that uses your local IP.

## 3. Local IP Tunnel (Cloudflare)
*Recommendation: Run the scraper worker on your local machine to use your residential IP.*
1. Install `cloudflared`.
2. Update `infra/tunnel/config.yml` with your tunnel ID.
3. Expose the worker port if needed, or simply run the docker-compose stack locally.

## 4. Mobile App (Flutter)
1. **Install dependencies**: `cd mobile && flutter pub get`
2. **Update API URL**: In `lib/main.dart`, change `apiUrl` to your production/tunnel URL.
3. **Run**: `flutter run`

## 5. Usage
1. Open Instagram.
2. Find a Reel (Recipe, Code, Tutorial).
3. Tap **Share** -> Select **ReelRecall**.
4. Wait ~45 seconds for a formatted PDF in your Telegram chat!

---
**Tech Stack**: Flutter, FastAPI, Celery, Redis, Gemini 1.5 Flash, yt-dlp, FFmpeg.
**Mode**: [PLAN-reel-recall.md](docs/PLAN-reel-recall.md)
