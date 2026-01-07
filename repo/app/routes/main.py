"""
Main routes and home endpoint
"""

from flask import Blueprint, jsonify, current_app

bp = Blueprint('main', __name__)


@bp.route('/')
@bp.route('/api')
def home():
    """Home endpoint with API information."""
    return jsonify({
        'name': current_app.config['API_TITLE'],
        'version': current_app.config['API_VERSION'],
        'endpoints': {
            'tasks': '/api/tasks',
            'projects': '/api/projects',
            'health': '/api/health'
        },
        'documentation': 'See .github/ folder for project documentation'
    })


@bp.route('/api/health')
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'Task Management API'
    })
