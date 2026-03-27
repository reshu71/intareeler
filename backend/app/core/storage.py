from google.cloud import storage
from app.core.config import settings
import logging
import os

logger = logging.getLogger(__name__)

class StorageManager:
    def __init__(self):
        self.bucket_name = settings.GCS_BUCKET_NAME
        # Assumes GOOGLE_APPLICATION_CREDENTIALS is set in env
        try:
            self.client = storage.Client()
            self.bucket = self.client.bucket(self.bucket_name)
        except Exception as e:
            logger.warning(f"GCS Client failed to initialize: {e}. Falling back to local storage only.")
            self.client = None

    def upload_file(self, local_path, destination_blob_name):
        """
        Uploads a file to GCS.
        """
        if not self.client:
            logger.error("GCS Client not initialized.")
            return None
            
        try:
            blob = self.bucket.blob(destination_blob_name)
            blob.upload_from_filename(local_path)
            logger.info(f"File {local_path} uploaded to {destination_blob_name}.")
            return blob.public_url
        except Exception as e:
            logger.error(f"Error uploading to GCS: {e}")
            return None

    def get_signed_url(self, blob_name, expiration=3600):
        """
        Generates a signed URL for a private GCS blob.
        """
        if not self.client:
            return None
        blob = self.bucket.blob(blob_name)
        return blob.generate_signed_url(expiration=expiration)
