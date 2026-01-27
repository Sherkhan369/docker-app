"""
Task Update Tool

This MCP tool allows the AI agent to update tasks.
"""

from typing import Dict, Any, Optional
from uuid import UUID
from sqlmodel import Session, select

from ...models.task import Task


class TaskUpdateTool:
    """
    MCP Tool for updating tasks.

    This tool allows the AI agent to update existing tasks in the database.
    It accepts a user_id to ensure proper user isolation.
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def update_task(
        self,
        user_id: UUID,
        task_id: UUID,
        title: Optional[str] = None,
        description: Optional[str] = None,
        due_date: Optional[str] = None,
        is_complete: Optional[bool] = None
    ) -> Dict[str, Any]:
        """
        Update an existing task.

        Args:
            user_id: ID of the user who owns the task
            task_id: ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)
            due_date: New due date in ISO format (optional)
            is_complete: New completion status (optional)

        Returns:
            Dictionary with success status and task information
        """
        try:
            # Verify the task belongs to the user
            statement = select(Task).where(
                Task.id == task_id,
                Task.user_id == user_id
            )
            task = self.db_session.exec(statement).first()

            if not task:
                return {
                    "success": False,
                    "message": f"Task with ID {task_id} not found or doesn't belong to user"
                }

            # Update fields if provided
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if due_date is not None:
                from datetime import datetime
                task.due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            if is_complete is not None:
                task.is_complete = is_complete

            # Update the timestamp
            task.updated_at = task.updated_at  # This will trigger the model's event handler

            # Commit changes
            self.db_session.add(task)
            self.db_session.commit()
            self.db_session.refresh(task)

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Successfully updated task '{task.title}'",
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
                "message": f"Failed to update task: {str(e)}"
            }