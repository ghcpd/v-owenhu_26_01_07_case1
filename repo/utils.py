"""
Legacy utility functions - kept for backward compatibility.
New code should use app.utils instead.
"""

# This file is kept for backward compatibility
# All utilities have been moved to app/utils.py
from app.utils import validate_task, validate_project, generate_id as generate_task_id, format_response

__all__ = ['validate_task', 'validate_project', 'generate_task_id', 'format_response']
