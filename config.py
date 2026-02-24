"""Configuration module for Resume Ranker."""

import os

class Config:
    """Application configuration class."""
    
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'pdf'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    @staticmethod
    def init_app():
        """Initialize application with config settings."""
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)