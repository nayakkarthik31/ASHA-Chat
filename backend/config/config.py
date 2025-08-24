import os
from typing import Dict, Any


class Config:
    """Base configuration class."""
    
    SECRET_KEY: str = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False
    SQLALCHEMY_DATABASE_URI: str = os.environ.get('DATABASE_URL') or 'postgresql://postgres:password@localhost:9002/chatdb'
    OPEN_WEBUI_URL: str = os.environ.get('OPEN_WEBUI_URL') or 'http://localhost:3000'
    
    @staticmethod
    def init_app(app) -> None:
        """Initialize application configuration."""
        pass


class DevelopmentConfig(Config):
    """Development configuration."""
    
    DEBUG: bool = True
    FLASK_ENV: str = 'development'


class ProductionConfig(Config):
    """Production configuration."""
    
    DEBUG: bool = False
    FLASK_ENV: str = 'production'


class TestingConfig(Config):
    """Testing configuration."""
    
    TESTING: bool = True
    SQLALCHEMY_DATABASE_URI: str = 'sqlite:///:memory:'


config: Dict[str, Any] = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
