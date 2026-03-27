import os
import yt_dlp
import logging

logger = logging.getLogger(__name__)

class ReelDownloader:
    def __init__(self, download_path="backend/tmp", cookie_path=None):
        self.download_path = download_path
        self.cookie_path = cookie_path
        if not os.path.exists(download_path):
            os.makedirs(download_path)

    def download(self, url):
        """
        Download a Reel video using yt-dlp.
        Returns the path to the downloaded file.
        """
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': f'{self.download_path}/%(id)s.%(ext)s',
            'quiet': True,
            'no_warnings': True,
        }

        if self.cookie_path and os.path.exists(self.cookie_path) and os.path.getsize(self.cookie_path) > 0:
            ydl_opts['cookiefile'] = self.cookie_path
            print(f"DEBUG: Using cookies from {self.cookie_path}")
        else:
            print(f"DEBUG WARNING: No valid cookies.txt found or file is empty at {self.cookie_path}")

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
                logger.info(f"Downloaded video to {filename}")
                return filename, info
        except Exception as e:
            logger.error(f"Error downloading Reel: {e}")
            raise

if __name__ == "__main__":
    # Test script
    logging.basicConfig(level=logging.INFO)
    downloader = ReelDownloader()
    # Replace with a real Reel URL if testing manually
    # url = "https://www.instagram.com/reels/..."
    # downloader.download(url)
