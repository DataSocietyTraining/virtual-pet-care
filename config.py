import os

class Config:
    # Database URI, using SQLite for development and environment variable for production
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///pets.db'
    
    # Disable modification tracking to save memory
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Secret key for session management, form handling (CSRF protection)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_secret_key_here'
    
    # For Flask-WTF form handling to enable CSRF protection
    WTF_CSRF_ENABLED = True
    
    # Optional: Set the maximum size of uploaded files (in bytes)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB limit
