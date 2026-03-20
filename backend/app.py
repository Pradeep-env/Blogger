from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta
import os
from dotenv import load_dotenv

#blueprints
from routes.auth import auth_bp
from routes.profile import profile_bp

load_dotenv()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)

    # Configuration
    # Separate secrets for different purposes
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'solo-leveling-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://localhost/solo_fitness')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # JWT Configuration - Access Token
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-access-secret-change-in-production')
    app.config['JWT_TOKEN_LOCATION'] = ['cookies']
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(minutes=120)

    # JWT Configuration - Refresh Token
    app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(days=7)

    # Cookie Security Settings
    app.config['JWT_COOKIE_SECURE'] = True
    app.config['JWT_COOKIE_HTTPONLY'] = True
    app.config['JWT_COOKIE_SAMESITE'] = 'None'
    app.config['JWT_SESSION_COOKIE'] = False
    app.config['JWT_COOKIE_CSRF_HTTPONLY'] = False
    # CSRF Protection
    app.config['JWT_COOKIE_CSRF_PROTECT'] = True
    app.config['JWT_CSRF_IN_COOKIES'] = True
    app.config['JWT_CSRF_CHECK_FORM'] = False

    # Separate cookie names for access and refresh tokens
    app.config['JWT_ACCESS_COOKIE_NAME'] = 'access_token'
    app.config['JWT_REFRESH_COOKIE_NAME'] = 'refresh_token'
    app.config['JWT_ACCESS_COOKIE_PATH'] = '/'
    app.config['JWT_REFRESH_COOKIE_PATH'] = '/api/auth/refresh'

    # Initialize extensions
    from models import db
    db.init_app(app)
    jwt.init_app(app)

    # CORS configuration
    CORS(app,
     origins=[
         'http://localhost:5001',
         'http://localhost:5173',
     ],
     supports_credentials=True,
     allow_headers=[
         'Content-Type', 
         'Authorization',
         'X-CSRF-TOKEN'
     ],
     expose_headers=[
         'Content-Type',
         'X-CSRF-TOKEN'
     ],
     methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS']
    )

    # Create tables
    with app.app_context():
        db.create_all()

    #register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(profile_bp)
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=8000, host='localhost')
