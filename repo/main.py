"""
Task Management API - Entry point for the Flask application.

Run this file to start the development server.
"""

import os
from app import create_app
from app.config import config

# Get environment from environment variable, default to development
env = os.environ.get('FLASK_ENV', 'development')
app = create_app(config.get(env, config['default']))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
