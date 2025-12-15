from flask import Flask
from flask_login import LoginManager
from config import Config
from models import db, User
from routes import main
from email_service import mail
from cloud_storage import CloudStorageService
import os

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    mail.init_app(app)
    
    # Initialize cloud storage
    cloud_storage = CloudStorageService()
    cloud_storage.init_app(app)
    app.cloud_storage = cloud_storage
    
    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints
    app.register_blueprint(main)
    
    # Create upload directory
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    with app.app_context():
        # Create database tables
        db.create_all()
    
    print("=" * 60)
    print("Flask Application Starting...")
    print("Server will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    app.run(debug=True, host='127.0.0.1', port=5000)

