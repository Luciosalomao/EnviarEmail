from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

basedir = os.path.abspath(os.path.dirname(__file__))
env_path = os.path.join(basedir, '..', '.env')
load_dotenv(env_path)


def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-padrao')
    app.config['SENDER_NAME'] = os.getenv('SENDER_NAME', 'Meu Site')
    app.config['SENDER_EMAIL'] = os.getenv('SENDER_EMAIL')
    app.config['BREVO_API_KEY'] = os.getenv('BREVO_API_KEY')
    app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

    CORS(app)

    from app.routes.email_routes import email_bp
    app.register_blueprint(email_bp, url_prefix='/')

    return app