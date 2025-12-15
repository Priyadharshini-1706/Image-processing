import boto3
from botocore.exceptions import ClientError
from flask import current_app
import os
from werkzeug.utils import secure_filename
import uuid

class CloudStorageService:
    """Service for managing cloud storage operations"""
    
    def __init__(self, app=None):
        self.app = app
        self.s3_client = None
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Initialize the cloud storage service"""
        self.app = app
        try:
            self.s3_client = boto3.client(
                's3',
                aws_access_key_id=app.config['AWS_ACCESS_KEY_ID'],
                aws_secret_access_key=app.config['AWS_SECRET_ACCESS_KEY'],
                region_name=app.config['AWS_REGION'],
                endpoint_url=app.config.get('S3_ENDPOINT_URL')
            )
            self.bucket_name = app.config['S3_BUCKET_NAME']
        except Exception as e:
            current_app.logger.error(f"Failed to initialize S3 client: {str(e)}")
            self.s3_client = None
    
    def upload_file(self, file, folder='images'):
        """
        Upload a file to cloud storage
        
        Args:
            file: File object from Flask request
            folder: Folder path in bucket
            
        Returns:
            dict: Contains 'url', 'key', 'filename' or None if failed
        """
        if not self.s3_client:
            return None
        
        try:
            # Generate unique filename
            original_filename = secure_filename(file.filename)
            file_ext = os.path.splitext(original_filename)[1]
            unique_filename = f"{uuid.uuid4()}{file_ext}"
            s3_key = f"{folder}/{unique_filename}"
            
            # Upload to S3
            self.s3_client.upload_fileobj(
                file,
                self.bucket_name,
                s3_key,
                ExtraArgs={'ContentType': file.content_type}
            )
            
            # Generate URL
            if self.app.config.get('S3_ENDPOINT_URL'):
                # Custom endpoint (e.g., DigitalOcean Spaces, MinIO)
                url = f"{self.app.config['S3_ENDPOINT_URL']}/{self.bucket_name}/{s3_key}"
            else:
                # AWS S3
                url = f"https://{self.bucket_name}.s3.{self.app.config['AWS_REGION']}.amazonaws.com/{s3_key}"
            
            return {
                'url': url,
                'key': s3_key,
                'filename': unique_filename
            }
        except ClientError as e:
            current_app.logger.error(f"Error uploading file to S3: {str(e)}")
            return None
        except Exception as e:
            current_app.logger.error(f"Unexpected error uploading file: {str(e)}")
            return None
    
    def delete_file(self, s3_key):
        """
        Delete a file from cloud storage
        
        Args:
            s3_key: S3 object key
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.s3_client:
            return False
        
        try:
            self.s3_client.delete_object(
                Bucket=self.bucket_name,
                Key=s3_key
            )
            return True
        except ClientError as e:
            current_app.logger.error(f"Error deleting file from S3: {str(e)}")
            return False
        except Exception as e:
            current_app.logger.error(f"Unexpected error deleting file: {str(e)}")
            return False
    
    def get_presigned_url(self, s3_key, expiration=3600):
        """
        Generate a presigned URL for temporary access
        
        Args:
            s3_key: S3 object key
            expiration: URL expiration time in seconds (default 1 hour)
            
        Returns:
            str: Presigned URL or None if failed
        """
        if not self.s3_client:
            return None
        
        try:
            url = self.s3_client.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.bucket_name, 'Key': s3_key},
                ExpiresIn=expiration
            )
            return url
        except ClientError as e:
            current_app.logger.error(f"Error generating presigned URL: {str(e)}")
            return None
        except Exception as e:
            current_app.logger.error(f"Unexpected error generating presigned URL: {str(e)}")
            return None
    
    def file_exists(self, s3_key):
        """
        Check if a file exists in cloud storage
        
        Args:
            s3_key: S3 object key
            
        Returns:
            bool: True if file exists, False otherwise
        """
        if not self.s3_client:
            return False
        
        try:
            self.s3_client.head_object(Bucket=self.bucket_name, Key=s3_key)
            return True
        except ClientError:
            return False
        except Exception as e:
            current_app.logger.error(f"Error checking file existence: {str(e)}")
            return False

