import os
import logging
from flask import Flask
from flask_login import LoginManager

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "default_secret_key_for_development")

# Configure login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# Import routes after app initialization to avoid circular imports
from routes import *
from models import User

@login_manager.user_loader
def load_user(user_id):
    from data_manager import get_user_by_id
    return get_user_by_id(user_id)
