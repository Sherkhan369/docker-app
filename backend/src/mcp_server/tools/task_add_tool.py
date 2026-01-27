"""
Task Add Tool

This MCP tool allows the AI agent to create new tasks.
"""

from datetime import datetime
from typing import Dict, Any, Optional
from uuid import UUID
from sqlmodel import Session

from ...models.task import Task


class TaskAddTool:
    """
    MCP Tool for adding tasks.

    This tool allows the AI agent to create new tasks in the database.
    It accepts a user_id to ensure proper user isolation.
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def add_task(
        self,
        user_id: UUID,
        title: str,
        description: Optional[str] = None,
        due_date: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Add a new task to the database.

        Args:
            user_id: ID of the user creating the task
            title: Title of the task
            description: Optional description of the task
            due_date: Optional due date in ISO format

        Returns:
            Dictionary with success status and task information
        """
        try:
            # Create the task
            task = Task(
                user_id=user_id,
                title=title,
                description=description,
                due_date=datetime.fromisoformat(due_date.replace('Z', '+00:00')) if due_date else None,
                is_complete=False
            )

            # Add to database
            self.db_session.add(task)
            self.db_session.commit()
            self.db_session.refresh(task)

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Successfully created task '{title}'",
                "task_details": {
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "due_date": task.due_date.isoformat() if task.due_date else None,
                    "is_complete": task.is_complete
                }
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to create task: {str(e)}"
            }