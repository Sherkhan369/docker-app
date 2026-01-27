"""
Task Delete Tool

This MCP tool allows the AI agent to delete tasks.
"""

from typing import Dict, Any
from uuid import UUID
from sqlmodel import Session, select

from ...models.task import Task


class TaskDeleteTool:
    """
    MCP Tool for deleting tasks.

    This tool allows the AI agent to delete tasks from the database.
    It accepts a user_id to ensure proper user isolation.
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def delete_task(
        self,
        user_id: UUID,
        task_id: UUID
    ) -> Dict[str, Any]:
        """
        Delete a task.

        Args:
            user_id: ID of the user who owns the task
            task_id: ID of the task to delete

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

            # Delete the task
            self.db_session.delete(task)
            self.db_session.commit()

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Successfully deleted task '{task.title}'"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to delete task: {str(e)}"
            }