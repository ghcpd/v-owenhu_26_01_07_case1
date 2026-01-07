"""
Data models for tasks and projects
"""

from datetime import datetime


# In-memory storage (would be database in production)
tasks_db = {}
projects_db = {}


class Task:
    """Task model"""
    
    def __init__(self, task_id, title, description='', status='open', 
                 priority='medium', assignee=None, labels=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.assignee = assignee
        self.labels = labels or []
        self.created_at = datetime.utcnow().isoformat()
        self.updated_at = datetime.utcnow().isoformat()
    
    def to_dict(self):
        """Convert task to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'priority': self.priority,
            'assignee': self.assignee,
            'labels': self.labels,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    def update(self, data):
        """Update task attributes"""
        updatable_fields = ['title', 'description', 'status', 'priority', 'assignee', 'labels']
        for field in updatable_fields:
            if field in data:
                setattr(self, field, data[field])
        self.updated_at = datetime.utcnow().isoformat()


class Project:
    """Project model"""
    
    def __init__(self, project_id, name, description='', status='active', 
                 owner=None, milestone=None):
        self.id = project_id
        self.name = name
        self.description = description
        self.status = status
        self.owner = owner
        self.milestone = milestone
        self.created_at = datetime.utcnow().isoformat()
        self.updated_at = datetime.utcnow().isoformat()
    
    def to_dict(self):
        """Convert project to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'status': self.status,
            'owner': self.owner,
            'milestone': self.milestone,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    def update(self, data):
        """Update project attributes"""
        updatable_fields = ['name', 'description', 'status', 'owner', 'milestone']
        for field in updatable_fields:
            if field in data:
                setattr(self, field, data[field])
        self.updated_at = datetime.utcnow().isoformat()
