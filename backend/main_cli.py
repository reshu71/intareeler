import sys
import os
import logging
from app.core.config import settings
from scraper.downloader import ReelDownloader
from scraper.processor import VideoProcessor
from app.core.gemini_extractor import GeminiExtractor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main(url):
    print(f"--- ReelRecall Phase 1: Core Intelligence ---")
    
    # 1. Download
    print(f"Step 1: Downloading {url}...")
    downloader = ReelDownloader(cookie_path=settings.COOKIE_PATH)
    video_path, info = downloader.download(url)
    print(f"Downloaded: {video_path}")

    # 2. Process
    print(f"Step 2: Compressing for Gemini...")
    processor = VideoProcessor()
    proc_video_path = processor.compress_for_gemini(video_path)
    print(f"Processed: {proc_video_path}")

    # 3. AI Extraction
    print(f"Step 3: Extracting via Gemini 1.5 Flash...")
    extractor = GeminiExtractor(api_key=settings.GEMINI_API_KEY)
    extraction = extractor.extract_info(proc_video_path)
    
    print("\n--- EXTRACTION RESULT ---")
    import json
    print(json.dumps(extraction, indent=2))
    
    # Save markdown version for local check
    output_md = f"extraction_{os.path.basename(video_path)}.md"
    with open(output_md, "w") as f:
        f.write(f"# {extraction.get('title', 'Extracted Reel')}\n\n")
        f.write(f"**Creator**: {extraction.get('creator', 'Unknown')}\n\n")
        f.write(f"## Summary\n{extraction.get('summary', '')}\n\n")
        f.write(f"## {extraction.get('category', 'Details')}\n")
        
        details = extraction.get('details', {})
        if details.get('ingredients'):
            f.write("### Ingredients\n")
            for item in details['ingredients']:
                f.write(f"- {item}\n")
        
        if details.get('steps'):
            f.write("### Steps\n")
            for step in details['steps']:
                f.write(f"{step}\n")

        if details.get('code_blocks'):
            f.write("### Code Blocks\n")
            f.write(f"```python\n{details['code_blocks']}\n```\n")
            
    print(f"\nSaved local markdown to {output_md}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main_cli.py <reel_url>")
    else:
        main(sys.argv[1])
