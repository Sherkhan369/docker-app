"""
Task List Tool

This MCP tool allows the AI agent to list tasks.
"""

from typing import Dict, Any, List
from uuid import UUID
from sqlmodel import Session, select

from ...models.task import Task


class TaskListTool:
    """
    MCP Tool for listing tasks.

    This tool allows the AI agent to retrieve tasks from the database.
    It accepts a user_id to ensure proper user isolation.
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def list_tasks(
        self,
        user_id: UUID,
        include_completed: bool = False
    ) -> Dict[str, Any]:
        """
        List tasks for a specific user.

        Args:
            user_id: ID of the user whose tasks to list
            include_completed: Whether to include completed tasks

        Returns:
            Dictionary with success status and task list
        """
        try:
            # Build query based on whether to include completed tasks
            statement = select(Task).where(Task.user_id == user_id)

            if not include_completed:
                statement = statement.where(Task.is_complete == False)

            # Execute query
            tasks = self.db_session.exec(statement).all()

            # Format results
            task_list = []
            for task in tasks:
                task_dict = {
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "is_complete": task.is_complete,
                    "created_at": task.created_at.isoformat(),
                    "updated_at": task.updated_at.isoformat()
                }
                if task.due_date:
                    task_dict["due_date"] = task.due_date.isoformat()

                task_list.append(task_dict)

            return {
                "success": True,
                "tasks": task_list,
                "count": len(task_list),
                "message": f"Found {len(task_list)} tasks"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to list tasks: {str(e)}"
            }