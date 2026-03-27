# ReelRecall: A Technical Deep Dive
*Autonomous Multimodal Extraction Architecture*

## 1. Abstract
ReelRecall addresses the "Information Persistence Gap" in short-form video content. Current social media platforms treat content as ephemeral assets. ReelRecall introduces an autonomous pipeline that uses Multimodal Large Language Models (MLLMs) to transform temporal visual data into static, structured knowledge documents (PDFs).

## 2. System Architecture & Components

### 2.1 Asynchronous Task Management
Processing high-resolution video requires significant compute time (30-60s). A synchronous API would timeout.
- **Solution**: Implementing a **Producer-Consumer Pattern** via Celery.
- **Benefit**: The API acknowledges the request instantly (`202 Queued`), and the user polls for status, resulting in a 100% responsive UI regardless of processing load.

### 2.2 The "IG Wall" Bypass (Cookie Synchronization)
Instagram implements aggressive anti-bot measures, including dynamic challenges and session-bound content.
- **Technique**: **Browser-Guided Session Injection**.
- **Implementation**: Instead of brittle username/password logins, we utilize `tools/export_cookies.py` to extract authenticated session cookies from the host's Chrome/Firefox profile (`Netscape` format). This "human-in-the-loop" authentication method is currently the most robust way to process private or age-restricted Reels.

## 3. Multimodal Analysis Strategy

### 3.1 Space-Time Downsampling
LLMs like Gemini have token limits per "frame". Uploading a 4K 60FPS video is inefficient and costs significant tokens.
- **Technique**: **Heuristic Pre-processing**.
- **Execution**: We downsample to `480p` and a low framerate (`2 FPS`). This preserves visual semantic clarity (text is still readable, ingredients are visible) while reducing token consumption by ~90%.

### 3.2 Prompt Engineering for Structure
We utilize a **Strict-Schema Prompting** technique. Gemini is instructed to output a JSON object with specific keys (`category`, `summary`, `details`). This allows the Python backend to feed the data directly into the `PDFGenerator` without complex regex parsing.

## 4. Design Philosophy

### 4.1 Visceral Response (UI/UX)
Consistent with **Premium AI Aesthetics**, the Web UI uses:
- **Glassmorphism**: Translucent cards over a dark gradient background.
- **Progressive Disclosure**: The pipeline monitor only appears when an active job is running, keeping the home screen clean (Hick’s Law).
- **Vibrant Accents**: Use of `orange-600` (Energy/Recall) against `#0a0a0a` (Focus/Depth).

## 5. Security & Isolation
- **Dockerization**: The entire stack is containerized. The `ffmpeg` binaries and `yt-dlp` dependencies are isolated from the host OS, ensuring consistent behavior across Linux, macOS, and Windows.
- **Environment Safety**: Secrets are never hardcoded. All keys (`GEMINI_API_KEY`, etc.) are pulled from `.env` files which are strictly excluded from version control via `.gitignore`.

## 6. Conclusion
ReelRecall demonstrates the efficacy of combining modern asynchronous backend patterns with cutting-edge multimodal AI. It successfully automates the conversion of complex visual narratives into structured, actionable documentation.

---
**Version**: 1.0.0  
**Author**: Antigravity AI  
**Date**: March 2026
