"""
Basic tests for the Task Management API
"""

import unittest
import json
from app import create_app
from app.config import TestingConfig
from app.models import tasks_db, projects_db


class TestTaskAPI(unittest.TestCase):
    """Test cases for task endpoints"""
    
    def setUp(self):
        """Set up test client and clear database"""
        self.app = create_app(TestingConfig)
        self.client = self.app.test_client()
        tasks_db.clear()
        projects_db.clear()
    
    def test_home(self):
        """Test home endpoint"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['name'], 'Task Management API')
    
    def test_create_task(self):
        """Test creating a new task"""
        task_data = {
            'title': 'Test Task',
            'description': 'Test description',
            'priority': 'high'
        }
        response = self.client.post('/api/tasks',
                                   data=json.dumps(task_data),
                                   content_type='application/json')
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['data']['title'], 'Test Task')
    
    def test_create_task_without_title(self):
        """Test creating task without required title"""
        task_data = {'description': 'Test'}
        response = self.client.post('/api/tasks',
                                   data=json.dumps(task_data),
                                   content_type='application/json')
        self.assertEqual(response.status_code, 400)
    
    def test_get_tasks(self):
        """Test getting all tasks"""
        response = self.client.get('/api/tasks')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')


class TestProjectAPI(unittest.TestCase):
    """Test cases for project endpoints"""
    
    def setUp(self):
        """Set up test client and clear database"""
        self.app = create_app(TestingConfig)
        self.client = self.app.test_client()
        tasks_db.clear()
        projects_db.clear()
    
    def test_create_project(self):
        """Test creating a new project"""
        project_data = {
            'name': 'Test Project',
            'description': 'Test description'
        }
        response = self.client.post('/api/projects',
                                   data=json.dumps(project_data),
                                   content_type='application/json')
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['data']['name'], 'Test Project')
    
    def test_get_projects(self):
        """Test getting all projects"""
        response = self.client.get('/api/projects')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')


if __name__ == '__main__':
    unittest.main()
