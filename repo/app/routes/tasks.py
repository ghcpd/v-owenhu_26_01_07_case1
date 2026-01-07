"""
Task management routes
"""

from flask import Blueprint, request, jsonify
from app.models import Task, tasks_db
from app.utils import validate_task, generate_id, format_response

bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')


@bp.route('', methods=['GET'])
def get_tasks():
    """Get all tasks with optional filtering."""
    status = request.args.get('status')
    priority = request.args.get('priority')
    
    tasks = list(tasks_db.values())
    
    # Apply filters
    if status:
        tasks = [t for t in tasks if t.status == status]
    
    if priority:
        tasks = [t for t in tasks if t.priority == priority]
    
    return jsonify(format_response('success', data=[t.to_dict() for t in tasks]))


@bp.route('/<task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID."""
    task = tasks_db.get(task_id)
    
    if not task:
        return jsonify(format_response('error', message='Task not found')), 404
    
    return jsonify(format_response('success', data=task.to_dict()))


@bp.route('', methods=['POST'])
def create_task():
    """Create a new task."""
    data = request.get_json()
    
    # Validate task data
    is_valid, message = validate_task(data)
    if not is_valid:
        return jsonify(format_response('error', message=message)), 400
    
    # Create task
    task_id = generate_id()
    task = Task(
        task_id=task_id,
        title=data['title'],
        description=data.get('description', ''),
        status=data.get('status', 'open'),
        priority=data.get('priority', 'medium'),
        assignee=data.get('assignee'),
        labels=data.get('labels', [])
    )
    
    tasks_db[task_id] = task
    
    return jsonify(format_response('success', data=task.to_dict(), 
                                   message='Task created successfully')), 201


@bp.route('/<task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task."""
    task = tasks_db.get(task_id)
    
    if not task:
        return jsonify(format_response('error', message='Task not found')), 404
    
    data = request.get_json()
    task.update(data)
    
    return jsonify(format_response('success', data=task.to_dict(), 
                                   message='Task updated successfully'))


@bp.route('/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task by ID."""
    if task_id not in tasks_db:
        return jsonify(format_response('error', message='Task not found')), 404
    
    task = tasks_db.pop(task_id)
    
    return jsonify(format_response('success', data=task.to_dict(), 
                                   message='Task deleted successfully'))
