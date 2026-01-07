"""
Project management routes
"""

from flask import Blueprint, request, jsonify
from app.models import Project, projects_db
from app.utils import validate_project, generate_id, format_response

bp = Blueprint('projects', __name__, url_prefix='/api/projects')


@bp.route('', methods=['GET'])
def get_projects():
    """Get all projects."""
    projects = list(projects_db.values())
    return jsonify(format_response('success', data=[p.to_dict() for p in projects]))


@bp.route('/<project_id>', methods=['GET'])
def get_project(project_id):
    """Get a specific project by ID."""
    project = projects_db.get(project_id)
    
    if not project:
        return jsonify(format_response('error', message='Project not found')), 404
    
    return jsonify(format_response('success', data=project.to_dict()))


@bp.route('', methods=['POST'])
def create_project():
    """Create a new project."""
    data = request.get_json()
    
    # Validate project data
    is_valid, message = validate_project(data)
    if not is_valid:
        return jsonify(format_response('error', message=message)), 400
    
    # Create project
    project_id = generate_id()
    project = Project(
        project_id=project_id,
        name=data['name'],
        description=data.get('description', ''),
        status=data.get('status', 'active'),
        owner=data.get('owner'),
        milestone=data.get('milestone')
    )
    
    projects_db[project_id] = project
    
    return jsonify(format_response('success', data=project.to_dict(), 
                                   message='Project created successfully')), 201


@bp.route('/<project_id>', methods=['PUT'])
def update_project(project_id):
    """Update an existing project."""
    project = projects_db.get(project_id)
    
    if not project:
        return jsonify(format_response('error', message='Project not found')), 404
    
    data = request.get_json()
    project.update(data)
    
    return jsonify(format_response('success', data=project.to_dict(), 
                                   message='Project updated successfully'))


@bp.route('/<project_id>', methods=['DELETE'])
def delete_project(project_id):
    """Delete a project by ID."""
    if project_id not in projects_db:
        return jsonify(format_response('error', message='Project not found')), 404
    
    project = projects_db.pop(project_id)
    
    return jsonify(format_response('success', data=project.to_dict(), 
                                   message='Project deleted successfully'))
