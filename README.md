# ReelRecall: AI-Powered Instagram Content Extractor

**ReelRecall** is a modern, full-stack application that transforms Instagram Reels into structured, searchable, and professional PDF guides. By leveraging the multimodal capabilities of **Gemini 2.0 Flash**, it bridges the gap between ephemeral social media content and persistent, high-value knowledge.

---

## 🚀 Vision
Instagram Reels are a goldmine of recipes, tutorials, and technical insights, but they are inherently "lossy"—hard to search, impossible to copy, and easy to lose. **ReelRecall** provides a "Recall" mechanism that extracts the core substance of a video into a portable PDF format (Recipe, Code, or Step-by-Step Instructions).

## 🛠️ Tech Stack & Why

### **Backend Core (Python/FastAPI)**
- **FastAPI**: Chosen for its high performance and native support for asynchronous operations. It handles API requests for processing and job monitoring.
- **Celery + Redis**: A robust distributed task queue. This is **critical** because downloading and analyzing video is time-intensive. Celery allows the API to remain responsive while heavy-duty processing happens in the background.
- **yt-dlp**: The industry standard for media extraction, integrated with automated cookie synchronization to bypass Instagram's strict anti-scraping measures.

### **AI Engine (Gemini 2.0 Flash)**
- **Multimodal Video Analysis**: ReelRecall doesn't just "read text"; it *watches* the video. Gemini identifies ingredients in a kitchen, code snippets in an IDE, or physical movements in a tutorial.
- **Structured JSON Output**: By instructing the model to output valid JSON, the system ensures data can be reliably parsed into PDF layouts.

### **Frontend (Next.js 15+ & Tailwind CSS)**
- **Next.js**: Provides a premium, server-rendered foundation with instant "Turbopack" feedback.
- **Framer Motion**: Adds micro-animations to the "Pipeline Monitor" for a premium, alive feel.
- **Dark Premium Aesthetic**: A custom design system built with Tailwind, featuring glassmorphism and subtle radial glows to reflect high-end engineering.

---

## 🏗️ Technical Workflow (The "Pipeline")

1. **Authentication (Cookie Automation)**:
   The system includes a `tools/export_cookies.py` utility that pulls your current Instagram session from Chrome. This is the **only reliable way** to bypass Instagram's recent "Login Wall" for high-resolution Reel extraction.

2. **Multimodal Pre-processing**:
   To stay within LLM token limits and reduce latency, videos are intelligently compressed using `ffmpeg` (480p, 2 FPS) before being uploaded to Gemini's File API.

3. **Contextual Extraction**:
   The AI is prompted to categorize content into one of three domains:
   - **Recipe**: (Ingredients + Steps)
   - **Code**: (Language + Logic Blocks)
   - **Tutorial**: (Objective + Narrative Steps)

4. **PDF Engine (FPDF2)**:
   A custom generation engine that handles UTF-8 characters and dynamic layouts, ensuring summaries and steps are readable and professional.

---

## 🛠️ Quick Start

### 1. Requirements
- Docker & Docker Compose
- Gemini API Key (Google AI Studio)
- Telegram Bot Token & Chat ID

### 2. Setup
```bash
# Clone and enter
cd instagram_reel_app

# Set up environment
cp backend/.env.example backend/.env
# Edit backend/.env with your keys

# Start the stack
docker-compose -f infra/docker-compose.yml up -d
```

### 3. Sync Cookies (CRITICAL)
Run the following on your host machine to sync your browser session:
```bash
python3 tools/export_cookies.py
```

### 4. Use the Web UI
Navigate to `http://localhost:3000`, paste a URL, and watch your PDF get delivered to your phone!

---

## 🛡️ License & Ethics
This project is for personal educational use. Respect creators by using their content for personal reference and always adhere to Instagram's Terms of Service.

**Built by Antigravity AI for the next generation of content recall.**
