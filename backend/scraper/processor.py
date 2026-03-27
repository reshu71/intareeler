import ffmpeg
import os
import logging

logger = logging.getLogger(__name__)

class VideoProcessor:
    def __init__(self, output_dir="backend/tmp"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def compress_for_gemini(self, input_path, fps=2, scale=480):
        """
        Compress video to 480p at low FPS for Gemini optimization.
        """
        filename = os.path.basename(input_path)
        output_path = os.path.join(self.output_dir, f"proc_{filename}")
        
        try:
            # Scale to 480p height (maintaining aspect ratio) and set FPS
            (
                ffmpeg
                .input(input_path)
                .filter('scale', -2, scale)
                .filter('fps', fps=fps)
                .output(output_path, vcodec='libx264', crf=28, preset='faster', acodec='copy')
                .overwrite_output()
                .run(quiet=True)
            )
            logger.info(f"Compressed video to {output_path}")
            return output_path
        except ffmpeg.Error as e:
            logger.error(f"FFmpeg error: {e.stderr.decode() if e.stderr else str(e)}")
            raise

    def extract_thumbnail(self, input_path, timestamp="00:00:01"):
        """
        Extract a single thumbnail from the video.
        """
        filename = os.path.basename(input_path)
        thumb_path = os.path.join(self.output_dir, f"thumb_{os.path.splitext(filename)[0]}.jpg")
        
        try:
            (
                ffmpeg
                .input(input_path, ss=timestamp)
                .filter('scale', 640, -1)
                .output(thumb_path, vframes=1)
                .overwrite_output()
                .run(quiet=True)
            )
            return thumb_path
        except ffmpeg.Error as e:
            logger.error(f"Error extracting thumbnail: {e}")
            return None
