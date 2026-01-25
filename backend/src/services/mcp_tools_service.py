from typing import Dict, Any, Optional
from uuid import UUID
from sqlmodel import Session, select
from ..database.connection import get_session

from ..models.task import Task


class MCPTasksService:
    """Service for MCP tools that wrap existing task logic for AI agent use."""

    def __init__(self, user_id: UUID):
        self.user_id = user_id

    def create_task(self, title: str, description: Optional[str] = None, due_date: Optional[str] = None, priority: Optional[str] = "medium") -> Dict[str, Any]:
        """Create a new task."""
        session = None
        try:
            # Open a fresh session
            session = next(get_session())

            # Parse due_date if provided
            parsed_due_date = None
            if due_date:
                from datetime import datetime
                try:
                    parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                except ValueError:
                    # If parsing fails, try other common formats
                    try:
                        parsed_due_date = datetime.strptime(due_date, '%Y-%m-%d')
                    except ValueError:
                        parsed_due_date = None

            # Create the task object
            task = Task(
                user_id=self.user_id,
                title=title,
                description=description,
                is_complete=False,
                due_date=parsed_due_date,
                priority=priority
            )

            # Add to session and commit
            session.add(task)
            session.commit()
            session.refresh(task)

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Task '{title}' created successfully"
            }
        except Exception as e:
            # Rollback on ANY error
            if session:
                try:
                    session.rollback()
                except:
                    pass  # Ignore rollback errors

            # Log the exception for debugging
            import traceback
            print(f"Error creating task: {str(e)}")
            print(traceback.format_exc())
            return {
                "success": False,
                "error": "transaction_failed",
                "message": f"Error creating task: {str(e)}"
            }
        finally:
            # ALWAYS close the session in finally block
            if session:
                try:
                    session.close()
                except:
                    pass  # Ignore close errors

    def list_tasks(self, include_completed: bool = False) -> Dict[str, Any]:
        """List user's tasks."""
        session = None
        try:
            # Open a fresh session
            session = next(get_session())

            statement = select(Task).where(Task.user_id == self.user_id)

            if not include_completed:
                statement = statement.where(Task.is_complete == False)

            tasks = session.exec(statement).all()

            task_list = []
            for task in tasks:
                task_dict = {
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "is_complete": task.is_complete,
                    "created_at": task.created_at.isoformat(),
                    "due_date": task.due_date.isoformat() if task.due_date else None,
                    "priority": task.priority
                }

                task_list.append(task_dict)

            return {
                "success": True,
                "tasks": task_list,
                "count": len(task_list),
                "message": f"Found {len(task_list)} tasks"
            }
        except Exception as e:
            # Rollback on ANY error
            if session:
                try:
                    session.rollback()
                except:
                    pass  # Ignore rollback errors
            return {
                "success": False,
                "error": "transaction_failed",
                "message": f"Error listing tasks: {str(e)}"
            }
        finally:
            # ALWAYS close the session in finally block
            if session:
                try:
                    session.close()
                except:
                    pass  # Ignore close errors

    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None,
                   is_complete: Optional[bool] = None, due_date: Optional[str] = None, priority: Optional[str] = None) -> Dict[str, Any]:
        """Update an existing task."""
        session = None
        try:
            # Open a fresh session
            session = next(get_session())

            # Verify task belongs to user
            statement = select(Task).where(Task.id == UUID(task_id)).where(Task.user_id == self.user_id)
            task = session.exec(statement).first()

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
            if is_complete is not None:
                task.is_complete = is_complete
            if due_date is not None:
                from datetime import datetime
                try:
                    parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                    task.due_date = parsed_due_date
                except ValueError:
                    # If parsing fails, try other common formats
                    try:
                        parsed_due_date = datetime.strptime(due_date, '%Y-%m-%d')
                        task.due_date = parsed_due_date
                    except ValueError:
                        pass  # Keep the original due date if parsing fails
            if priority is not None:
                task.priority = priority

            session.add(task)
            session.commit()
            session.refresh(task)

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Task '{task.title}' updated successfully"
            }
        except Exception as e:
            # Rollback on ANY error
            if session:
                try:
                    session.rollback()
                except:
                    pass  # Ignore rollback errors
            return {
                "success": False,
                "error": "transaction_failed",
                "message": f"Error updating task: {str(e)}"
            }
        finally:
            # ALWAYS close the session in finally block
            if session:
                try:
                    session.close()
                except:
                    pass  # Ignore close errors

    def delete_task(self, task_id: str) -> Dict[str, Any]:
        """Delete a task."""
        session = None
        try:
            # Open a fresh session
            session = next(get_session())

            # Verify task belongs to user
            statement = select(Task).where(Task.id == UUID(task_id)).where(Task.user_id == self.user_id)
            task = session.exec(statement).first()

            if not task:
                return {
                    "success": False,
                    "message": f"Task with ID {task_id} not found or doesn't belong to user"
                }

            session.delete(task)
            session.commit()

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Task '{task.title}' deleted successfully"
            }
        except Exception as e:
            # Rollback on ANY error
            if session:
                try:
                    session.rollback()
                except:
                    pass  # Ignore rollback errors
            return {
                "success": False,
                "error": "transaction_failed",
                "message": f"Error deleting task: {str(e)}"
            }
        finally:
            # ALWAYS close the session in finally block
            if session:
                try:
                    session.close()
                except:
                    pass  # Ignore close errors

    def complete_task(self, task_id: str, is_complete: bool = True) -> Dict[str, Any]:
        """Mark a task as complete or incomplete."""
        session = None
        try:
            # Open a fresh session
            session = next(get_session())

            # Verify task belongs to user
            statement = select(Task).where(Task.id == UUID(task_id)).where(Task.user_id == self.user_id)
            task = session.exec(statement).first()

            if not task:
                return {
                    "success": False,
                    "message": f"Task with ID {task_id} not found or doesn't belong to user"
                }

            task.is_complete = is_complete
            session.add(task)
            session.commit()
            session.refresh(task)

            status = "completed" if is_complete else "marked as incomplete"
            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Task '{task.title}' {status} successfully"
            }
        except Exception as e:
            # Rollback on ANY error
            if session:
                try:
                    session.rollback()
                except:
                    pass  # Ignore rollback errors
            return {
                "success": False,
                "error": "transaction_failed",
                "message": f"Error updating task completion: {str(e)}"
            }
        finally:
            # ALWAYS close the session in finally block
            if session:
                try:
                    session.close()
                except:
                    pass  # Ignore close errors