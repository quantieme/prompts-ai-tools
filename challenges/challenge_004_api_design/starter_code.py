from typing import Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str
    priority: int
    created_at: datetime

class TaskManager:
    """RESTful API-style task manager with validation and error handling."""

    def __init__(self):
        # TODO: Initialize data structures
        pass

    def create_task(self, title: str, description: str = "", priority: int = 3) -> Dict:
        """
        Create a new task.

        Returns:
            {"status": 201, "data": Task} on success
            {"status": 400, "error": str} on validation error
        """
        # TODO: Implement with validation
        pass

    def get_task(self, task_id: int) -> Dict:
        """
        Get task by ID.

        Returns:
            {"status": 200, "data": Task} on success
            {"status": 404, "error": str} if not found
        """
        # TODO: Implement
        pass

    def list_tasks(self, status: Optional[str] = None, priority: Optional[int] = None) -> Dict:
        """
        List all tasks with optional filters.

        Returns:
            {"status": 200, "data": List[Task]}
        """
        # TODO: Implement with filtering
        pass

    def update_task_status(self, task_id: int, new_status: str) -> Dict:
        """
        Update task status.

        Returns:
            {"status": 200, "data": Task} on success
            {"status": 404, "error": str} if not found
            {"status": 400, "error": str} on invalid status
        """
        # TODO: Implement with validation
        pass

    def delete_task(self, task_id: int) -> Dict:
        """
        Delete task.

        Returns:
            {"status": 204} on success
            {"status": 404, "error": str} if not found
        """
        # TODO: Implement
        pass
