"""
Configuration settings for backend services
"""
import os
from datetime import timedelta


class Config:
    """Base configuration"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = os.environ.get('DEBUG', 'True') == 'True'
    
    # API settings
    API_TITLE = 'Weather & Agriculture Analytics API'
    API_VERSION = '1.0.0'
    
    # CORS settings
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*')
    
    # Model settings
    MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models')
    MODEL_RELOAD_INTERVAL = timedelta(hours=24)
    
    # Weather API settings (if integrating external APIs)
    WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY', '')
    WEATHER_API_BASE_URL = 'https://api.openweathermap.org/data/2.5'
    
    # Database settings (for future use)
    DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///data.db')
    
    # Logging settings
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = os.environ.get('LOG_FILE', 'backend.log')
    
    # Cache settings
    CACHE_TYPE = 'simple'
    CACHE_DEFAULT_TIMEOUT = 300
    
    # Rate limiting
    RATE_LIMIT_ENABLED = True
    RATE_LIMIT_PER_MINUTE = 60
    
    # Model thresholds
    CONFIDENCE_THRESHOLD = 0.7
    ANOMALY_THRESHOLD = 2.0  # Standard deviations
    
    # Alert thresholds
    ALERT_THRESHOLDS = {
        'temperature_high': 40,
        'temperature_low': 0,
        'humidity_high': 90,
        'wind_speed_high': 50,
        'rainfall_heavy': 100
    }


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Override with more secure settings
    SECRET_KEY = os.environ.get('SECRET_KEY')  # Must be set in production
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', 'https://yourdomain.com')


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
