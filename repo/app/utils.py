"""
Utility functions for task management and validation.
"""

import uuid
from datetime import datetime


def validate_task(data):
    """
    Validate task data before creation or update.
    
    Args:
        data: Dictionary containing task information
    
    Returns:
        tuple: (is_valid, message) - Boolean and error message if invalid
    """
    if not data:
        return False, "Task data is required"
    
    if 'title' not in data or not data['title']:
        return False, "Title is required"
    
    if len(data.get('title', '')) > 200:
        return False, "Title must be less than 200 characters"
    
    valid_statuses = ['open', 'in_progress', 'closed', 'blocked']
    if 'status' in data and data['status'] not in valid_statuses:
        return False, f"Status must be one of: {', '.join(valid_statuses)}"
    
    valid_priorities = ['low', 'medium', 'high', 'critical']
    if 'priority' in data and data['priority'] not in valid_priorities:
        return False, f"Priority must be one of: {', '.join(valid_priorities)}"
    
    return True, ""


def validate_project(data):
    """
    Validate project data before creation or update.
    
    Args:
        data: Dictionary containing project information
    
    Returns:
        tuple: (is_valid, message) - Boolean and error message if invalid
    """
    if not data:
        return False, "Project data is required"
    
    if 'name' not in data or not data['name']:
        return False, "Project name is required"
    
    if len(data.get('name', '')) > 100:
        return False, "Project name must be less than 100 characters"
    
    valid_statuses = ['active', 'archived', 'planning']
    if 'status' in data and data['status'] not in valid_statuses:
        return False, f"Status must be one of: {', '.join(valid_statuses)}"
    
    return True, ""


def generate_id():
    """
    Generate a unique identifier.
    
    Returns:
        str: UUID-based unique identifier
    """
    return str(uuid.uuid4())


def format_response(status, data=None, message=''):
    """
    Format API response in a consistent structure.
    
    Args:
        status: Response status ('success' or 'error')
        data: Response data payload
        message: Optional message to include
    
    Returns:
        dict: Formatted response dictionary
    """
    response = {
        'status': status,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    if data is not None:
        response['data'] = data
    
    if message:
        response['message'] = message
    
    return response
