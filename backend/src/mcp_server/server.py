"""
MCP Server for AI Chatbot Integration

This module implements an MCP (Model Context Protocol) server that exposes
task operations as tools for the AI agent to use. The server is stateless
and all state is persisted via the database through the MCP tools.
"""

import asyncio
from typing import Dict, Any, List
from uuid import UUID
from sqlmodel import Session

from .protocol import MCPProtocol
from ..services.mcp_tools_service import MCPTasksService


class MCPServer:
    """
    MCP Server implementation for task management tools.

    This server exposes task operations as MCP tools that the AI agent can use
    to perform operations on tasks. All tools accept user_id explicitly to
    enforce user isolation.
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.protocol = MCPProtocol()

    def register_tools(self, user_id: UUID):
        """Register all available tools for the given user."""
        # Register task creation tool
        self.protocol.register_tool(
            name="create_task",
            description="Create a new task with title and optional description, due date, and priority",
            parameters={
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the task"},
                    "description": {"type": "string", "description": "Optional description of the task"},
                    "due_date": {"type": "string", "description": "Optional due date for the task (ISO format)"},
                    "priority": {"type": "string", "description": "Priority level of the task (low, medium, high)", "enum": ["low", "medium", "high"]}
                },
                "required": ["title"]
            },
            handler=lambda params: MCPTasksService(user_id).create_task(
                title=params["title"],
                description=params.get("description"),
                due_date=params.get("due_date"),
                priority=params.get("priority", "medium")
            )
        )

        # Register task listing tool
        self.protocol.register_tool(
            name="list_tasks",
            description="List all tasks for the user, optionally including completed ones",
            parameters={
                "type": "object",
                "properties": {
                    "include_completed": {"type": "boolean", "description": "Whether to include completed tasks"}
                }
            },
            handler=lambda params: MCPTasksService(user_id).list_tasks(
                include_completed=params.get("include_completed", False)
            )
        )

        # Register task update tool
        self.protocol.register_tool(
            name="update_task",
            description="Update an existing task's properties",
            parameters={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "ID of the task to update"},
                    "title": {"type": "string", "description": "New title for the task"},
                    "description": {"type": "string", "description": "New description for the task"},
                    "is_complete": {"type": "boolean", "description": "Whether the task is complete"},
                    "due_date": {"type": "string", "description": "New due date for the task (ISO format)"},
                    "priority": {"type": "string", "description": "New priority level of the task (low, medium, high)", "enum": ["low", "medium", "high"]}
                }
            },
            handler=lambda params: MCPTasksService(user_id).update_task(
                task_id=params["task_id"],
                title=params.get("title"),
                description=params.get("description"),
                is_complete=params.get("is_complete"),
                due_date=params.get("due_date"),
                priority=params.get("priority")
            )
        )

        # Register task deletion tool
        self.protocol.register_tool(
            name="delete_task",
            description="Delete a task by its ID",
            parameters={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "ID of the task to delete"}
                },
                "required": ["task_id"]
            },
            handler=lambda params: MCPTasksService(user_id).delete_task(
                task_id=params["task_id"]
            )
        )

        # Register task completion tool
        self.protocol.register_tool(
            name="complete_task",
            description="Mark a task as complete or incomplete",
            parameters={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "ID of the task to update"},
                    "is_complete": {"type": "boolean", "description": "Whether the task should be marked as complete"}
                },
                "required": ["task_id", "is_complete"]
            },
            handler=lambda params: MCPTasksService(user_id).complete_task(
                task_id=params["task_id"],
                is_complete=params["is_complete"]
            )
        )

    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Get list of available tools."""
        return self.protocol.get_tool_descriptions()

    def execute_tool(self, tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a tool with given parameters."""
        return self.protocol.execute_tool(tool_name, params)

    async def process_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process an incoming MCP request.

        Args:
            request: Dictionary containing the tool name and parameters

        Returns:
            Dictionary containing the tool execution result
        """
        try:
            tool_name = request.get("tool_name")
            params = request.get("parameters", {})

            if not tool_name:
                return {
                    "error": "Missing tool_name in request",
                    "success": False
                }

            result = self.execute_tool(tool_name, params)
            return {
                "success": True,
                "result": result,
                "tool_name": tool_name
            }
        except Exception as e:
            return {
                "error": str(e),
                "success": False
            }


# Global server instance (in a real implementation, you'd want to manage this differently)
_mcp_server_instance = None


def get_mcp_server(db_session: Session) -> MCPServer:
    """Get or create the MCP server instance."""
    global _mcp_server_instance
    if _mcp_server_instance is None:
        _mcp_server_instance = MCPServer(db_session)
    return _mcp_server_instance