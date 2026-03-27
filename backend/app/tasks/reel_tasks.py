from app.core.celery_app import celery_app
from scraper.downloader import ReelDownloader
from scraper.processor import VideoProcessor
from app.core.gemini_extractor import GeminiExtractor
from app.core.config import settings
import logging
import os

logger = logging.getLogger(__name__)

@celery_app.task(name="app.tasks.reel_tasks.process_reel_task", bind=True)
def process_reel_task(self, url, user_id, job_id):
    """
    Asynchronous task to download, process, and extract info from a Reel.
    """
    print(f"DEBUG: Starting task {job_id} for {url}")
    from app.core.pdf_generator import PDFGenerator
    from app.core.telegram import TelegramBot
    
    self.update_state(state="PROGRESS", meta={"step": "Downloading Video"})
    
    video_path = None
    proc_video_path = None
    thumb_path = None
    pdf_path = None

    try:
        # 1. Download
        print(f"DEBUG: Downloading {url}")
        downloader = ReelDownloader(cookie_path=settings.COOKIE_PATH)
        video_path, info = downloader.download(url)
        print(f"DEBUG: Downloaded to {video_path}")
        
        # 2. Process
        self.update_state(state="PROGRESS", meta={"step": "Compressing Video for Gemini"})
        print(f"DEBUG: Compressing {video_path}")
        processor = VideoProcessor()
        proc_video_path = processor.compress_for_gemini(video_path)
        thumb_path = processor.extract_thumbnail(video_path)
        print(f"DEBUG: Compressed to {proc_video_path}")
        
        # 3. Extract (Gemini)
        self.update_state(state="PROGRESS", meta={"step": "AI Analysis in Progress"})
        print(f"DEBUG: Extracting info via Gemini")
        extractor = GeminiExtractor(api_key=settings.GEMINI_API_KEY)
        extraction = extractor.extract_info(proc_video_path)
        print(f"DEBUG: Extraction complete: {extraction.get('title')}")
        
        # 4. Generate PDF
        self.update_state(state="PROGRESS", meta={"step": "Generating PDF Document"})
        pdf_path = os.path.join(settings.DOWNLOAD_PATH, f"{job_id}.pdf")
        pdf_gen = PDFGenerator()
        pdf_gen.generate(extraction, thumb_path=thumb_path, output_path=pdf_path)
        print(f"DEBUG: PDF generated at {pdf_path}")
        
        # 5. Deliver to Telegram
        self.update_state(state="PROGRESS", meta={"step": "Delivering to Telegram"})
        bot = TelegramBot()
        bot.send_document_sync(
            pdf_path, 
            caption=f"✅ {extraction.get('title', 'Reel Recall')} parsed successfully!",
            chat_id=user_id
        )
        print(f"DEBUG: Delivered to Telegram user {user_id}")
        
        return {
            "status": "COMPLETED",
            "extraction": extraction,
            "pdf_path": pdf_path
        }

    except Exception as e:
        print(f"DEBUG ERROR: Task failed: {str(e)}")
        import traceback
        traceback.print_exc()
        # Return a simple dict instead of raising to avoid Celery serialization issues
        return {"status": "FAILED", "error": str(e)}
    finally:
        # Cleanup temp files
        for f in [video_path, proc_video_path, thumb_path, pdf_path]:
            if f and os.path.exists(f):
                try:
                    os.remove(f)
                    print(f"DEBUG: Cleaned up {f}")
                except Exception as ex:
                    print(f"DEBUG CLEANUP ERROR: {ex}")
