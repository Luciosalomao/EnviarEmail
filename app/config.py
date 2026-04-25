import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key')
    DEBUG = False
    BREVO_API_KEY = os.getenv('BREVO_API_KEY')
    SENDER_NAME = os.getenv('SENDER_NAME')
    SENDER_EMAIL = os.getenv('SENDER_EMAIL')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}