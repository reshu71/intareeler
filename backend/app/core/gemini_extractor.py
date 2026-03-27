import os
import google.generativeai as genai
import logging
import json

logger = logging.getLogger(__name__)

class GeminiExtractor:
    def __init__(self, api_key):
        if not api_key:
            raise ValueError("GEMINI_API_KEY is required")
        print(f"DEBUG: Configuring Gemini with key: {api_key[:5]}...{api_key[-5:] if len(api_key) > 10 else ''}")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('models/gemini-flash-latest')

    def extract_info(self, video_path, metadata=None):
        """
        Upload video to Gemini and extract structured information.
        """
        try:
            logger.info(f"Uploading {video_path} to Gemini...")
            video_file = genai.upload_file(path=video_path)
            
            # Wait for the video to be processed
            import time
            while video_file.state.name == "PROCESSING":
                time.sleep(2)
                video_file = genai.get_file(video_file.name)
            
            if video_file.state.name == "FAILED":
                raise ValueError(f"Gemini video processing failed: {video_file.state.name}")
            
            prompt = """
            You are a specialized document extractor for 'ReelRecall'. 
            Analyze this Instagram Reel video and extract all useful information.
            
            Identify the type of content: Recipe, Tutorial, Code, or General Info.
            
            Output your findings in a structured JSON format with the following keys:
            - title: A concise descriptive title.
            - creator: The creator's name if identifiable.
            - summary: A one-paragraph summary of the reel.
            - category: [Recipe, Tutorial, Code, Other]
            - details: 
                - ingredients: List of ingredients (if Recipe).
                - steps: Numbered list of instructions.
                - code_blocks: Triple-backticked code snippets (if Code).
                - links: Any mentioned URLs or social handles.
            
            Be extremely precise.
            """
            
            logger.info("Requesting generation from Gemini 1.5 Flash...")
            response = self.model.generate_content(
                [video_file, prompt],
                generation_config={"response_mime_type": "application/json"}
            )
            
            # Clean up the file in Gemini's cloud storage
            try:
                genai.delete_file(video_file.name)
                logger.info(f"Deleted Gemini file: {video_file.name}")
            except Exception as e:
                logger.warning(f"Failed to delete Gemini file: {e}")
            
            return json.loads(response.text)
        except Exception as e:
            logger.error(f"Gemini Extraction failed: {e}")
            raise
