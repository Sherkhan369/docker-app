"""
Task Complete Tool

This MCP tool allows the AI agent to mark tasks as complete or incomplete.
"""

from typing import Dict, Any
from uuid import UUID
from sqlmodel import Session, select

from ...models.task import Task


class TaskCompleteTool:
    """
    MCP Tool for completing tasks.

    This tool allows the AI agent to mark tasks as complete or incomplete.
    It accepts a user_id to ensure proper user isolation.
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def complete_task(
        self,
        user_id: UUID,
        task_id: UUID,
        is_complete: bool = True
    ) -> Dict[str, Any]:
        """
        Mark a task as complete or incomplete.

        Args:
            user_id: ID of the user who owns the task
            task_id: ID of the task to update
            is_complete: Whether the task should be marked as complete (default True)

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

            # Update completion status
            task.is_complete = is_complete

            # Commit changes
            self.db_session.add(task)
            self.db_session.commit()
            self.db_session.refresh(task)

            status = "completed" if is_complete else "marked as incomplete"
            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Successfully {status} task '{task.title}'",
                "task_details": {
                    "id": str(task.id),
                    "title": task.title,
                    "is_complete": task.is_complete
                }
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to update task completion: {str(e)}"
            }