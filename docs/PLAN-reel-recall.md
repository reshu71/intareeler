# PLAN-reel-recall: Ephemeral to Essential

## 1. Overview
ReelRecall is a multimodal extraction tool that converts Instagram Reels into searchable, structured documents (Recipes, Tutorials, Code). It leverages Gemini 1.5 Flash for video reasoning and delivers formatted PDFs via a Telegram Bot.

## 2. Project Type
**WEB + MOBILE + BACKEND**
- **Mobile**: Flutter (Share Integration)
- **Backend**: FastAPI + Celery + Redis
- **Infrastructure**: Railway.app (Cloud) + Cloudflare Tunnel (Local Scraper)

## 3. Success Criteria
- [ ] Share a Reel URL -> Receive a PDF on Telegram in < 60s.
- [ ] Accurate extraction of ingredients/steps/code blocks from video.
- [ ] Visual aids (thumbnails) included in the PDF.
- [ ] Scalable backend with background processing.

## 4. Tech Stack
| Layer | Technology | Rationale |
|-------|------------|-----------|
| **Mobile** | Flutter | Fast "Share Sheet" implementation on iOS/Android. |
| **Backend** | Python (FastAPI) | High-performance async API for job management. |
| **Task Queue** | Celery + Redis | Handles long-running video processing (30-60s). |
| **Core AI** | Gemini 1.5 Flash | Native video reasoning + large 1M context window. |
| **Scraper** | `yt-dlp` | Industry-standard video extraction tool. |
| **Storage** | Google Cloud Storage | Native integration with Gemini Files API. |
| **Delivery** | Telegram Bot API | Free, simple, supports native PDF delivery. |
| **Infra** | Railway & Cloudflared | Rapid cloud deployment + Local IP for scraping. |

## 5. File Structure
```
/
├── backend/                # FastAPI Application
│   ├── app/
│   │   ├── api/            # Endpoints (process, cookies)
│   │   ├── core/           # Gemini, GCS, Telegram Logic
│   │   ├── tasks/          # Celery workers
│   │   └── main.py         # Entry point
│   ├── scraper/            # yt-dlp + ffmpeg logic
│   └── requirements.txt
├── mobile/                 # Flutter Application
│   ├── lib/                # Share intent handling
│   └── pubspec.yaml
├── infra/                  # Docker & Tunneling
│   ├── docker-compose.yml
│   └── cloudflared.yml
└── docs/                   # Documentation & Plans
```

## 6. Implementation Phases

### Phase 1: Core Intelligence (Local Logic)
- **Primary Agent**: `backend-specialist`
- **Goal**: A CLI script that takes a URL and outputs a structured Markdown/JSON.
1. [ ] Set up Python environment with `yt-dlp` and `ffmpeg`.
2. [ ] Implement video compression: 480p, 1-2 FPS to reduce Gemini upload time.
3. [ ] Script Gemini 1.5 Flash prompt for "multimodal recipe/code extraction."
4. [ ] **Verify**: Run script locally with a cookie file and get a valid extraction.

### Phase 2: Backend Infrastructure
- **Primary Agent**: `backend-specialist`
- **Goal**: REST API for job submission and cookie management.
1. [ ] Build FastAPI skeleton with `/process-reel` and `/upload-cookies` endpoints.
2. [ ] Integrate Celery + Redis for background processing.
3. [ ] Set up GCS buckets for temporary video and PDF storage.
4. [ ] **Verify**: Submit a job through Swagger UI and see it progress through Celery.

### Phase 3: Delivery & Formatting
- **Primary Agent**: `backend-specialist`
- **Goal**: Convert output to PDF and send to Telegram.
1. [ ] Implement PDF generator using `fpdf2` (Markdown -> PDF).
2. [ ] Integrate Telegram Bot API for file delivery.
3. [ ] Add visual thumbnails from `ffmpeg` to the PDF layout.
4. [ ] **Verify**: Received a formatted PDF in the specified Telegram chat.

### Phase 4: Mobile Integration
- **Primary Agent**: `mobile-developer`
- **Goal**: Flutter app that receives URLs from the system share sheet.
1. [ ] Build minimal Flutter app with `receive_sharing_intent` package.
2. [ ] Connect mobile app to Backend API.
3. [ ] **Verify**: Share a Reel from Instagram app -> Trigger backend job.

### Phase 5: Deployment & Tunneling
- **Primary Agent**: `devops-engineer`
- **Goal**: Live production environment.
1. [ ] Deploy FastAPI/Redis/Celery on Railway.app.
2. [ ] Set up Cloudflare Tunnel (`cloudflared`) to run the scraper worker on a local Home IP.
3. [ ] **Verify**: End-to-end flow from Phone (Share) -> Cloud (API) -> Home (Scrape) -> Telegram (PDF).

## 7. Phase X: Verification Checklist
- [ ] No purple/violet hex codes in Flutter UI.
- [ ] Socratic Gate results incorporated.
- [ ] End-to-end "Share-to-Telegram" test successful.
- [ ] Security scan on API keys and Service Accounts.
