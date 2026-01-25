"""
Production-grade, spec-driven Todo Chatbot using MCP tools.

STRICT RULES:
- You MUST follow Spec-Driven Development
- You MUST NOT write logic inside the agent
- ALL task operations MUST be executed via MCP tools
- The agent is only allowed to:
  - understand intent
  - validate inputs
  - call the correct tool
  - format the response

TASK DATA MODEL (SOURCE OF TRUTH)
Task fields:
- id (UUID, required)
- title (string, required)
- description (string, optional)
- is_complete (boolean, default false)
- due_date (datetime, optional)
- priority (string, default 'medium')
- created_at (timestamp)

❌ Do NOT reference fields not listed above

DATABASE SESSION RULES (MANDATORY)
Every MCP tool MUST:
- open a fresh DB session
- wrap DB logic in try/except
- commit on success
- rollback on ANY exception
- close session in finally block

USER COMMAND RULES
1. ADD TASK
User example: "add a task 'buy bike' and description is '125 bike'"
Agent behavior: Extract title and description, Call Task Add Tool, Return created task ID

2. LIST TASKS
User example: "show me all tasks"
Agent behavior: Call Task List Tool, Display: id, title, description, completed

3. DELETE TASK (IMPORTANT)
User example: "delete task 'buy laptop'"
Agent behavior: NEVER delete by name directly, Call Task List Tool, If multiple tasks match title: ask user to confirm task_id, Delete ONLY by task_id, Call Task Delete Tool

4. UPDATE TASK
User example: "update task 123 to completed"
Agent behavior: Validate task_id, Call Task Update Tool, Confirm update

5. COMPLETE / INCOMPLETE TASK
User example: "mark task 123 as done"
Agent behavior: Call Task Complete Tool, Use boolean completed=true/false
"""

from openai import OpenAI
from typing import Dict, Any, Optional, List
from uuid import UUID
import json
import logging
import re
from datetime import datetime

from ..models.conversation import Conversation, ConversationCreate
from ..models.message import Message, MessageCreate
from ..services.conversation_service import ConversationService
from ..services.message_service import MessageService
from ..config import settings
from ..mcp_server.server import get_mcp_server


logger = logging.getLogger(__name__)


class TodoChatbotService:
    """
    Production-grade Todo Chatbot service that strictly follows the spec-driven approach.

    This service ensures that all task operations are performed through MCP tools,
    with proper database session handling and adherence to the defined task data model.
    """

    def __init__(self, db_session, user_id: UUID):
        self.db_session = db_session
        self.user_id = user_id
        self.conversation_service = ConversationService(db_session)
        self.message_service = MessageService(db_session)

        # Initialize MCP server with user context
        self.mcp_server = get_mcp_server(db_session)
        self.mcp_server.register_tools(user_id)

        # Configure OpenAI client with Gemini API
        if settings.GEMINI_API_KEY:
            self.client = OpenAI(
                api_key=settings.GEMINI_API_KEY,
                base_url=settings.GEMINI_BASE_URL
            )
            self.model_name = settings.GEMINI_MODEL_NAME
        else:
            logger.warning("GEMINI_API_KEY not set. Chat functionality will not work properly.")

    def process_message(
        self,
        user_message: str,
        conversation_id: Optional[UUID] = None
    ) -> Dict[str, Any]:
        """
        Process a user message following strict Todo Chatbot rules.

        Args:
            user_message: The message from the user
            conversation_id: Optional existing conversation ID, or new one will be created

        Returns:
            Dictionary containing response and operation details
        """
        # Get or create conversation
        if conversation_id:
            conversation = self.conversation_service.get_conversation_by_id(conversation_id)
            if not conversation or conversation.user_id != self.user_id:
                raise ValueError("Conversation not found or unauthorized access")
        else:
            # Create a new conversation
            conversation_create = ConversationCreate(user_id=self.user_id, title=f"Chat: {user_message[:50]}...")
            conversation = self.conversation_service.create_conversation(conversation_create)

        # Save user message
        user_message_obj = MessageCreate(
            conversation_id=conversation.id,
            role="user",
            content=user_message
        )
        saved_user_message = self.message_service.create_message(user_message_obj)

        # Get conversation history for context
        conversation_history = self._get_conversation_history(conversation.id)

        # Generate AI response using Todo Chatbot rules
        ai_response = self._generate_todo_chatbot_response(user_message, conversation_history)

        # Save AI response
        ai_message_obj = MessageCreate(
            conversation_id=conversation.id,
            role="assistant",
            content=ai_response
        )
        ai_message = self.message_service.create_message(ai_message_obj)

        # Update conversation timestamp
        from ..models.conversation import ConversationUpdate
        self.conversation_service.update_conversation(
            conversation.id,
            ConversationUpdate(title=conversation.title)  # Just to update the timestamp
        )

        return {
            "response": ai_response,
            "conversation_id": str(conversation.id),
            "messages": [
                {
                    "id": str(saved_user_message.id),
                    "role": saved_user_message.role,
                    "content": saved_user_message.content,
                    "timestamp": datetime.utcnow().isoformat()
                },
                {
                    "id": str(ai_message.id),
                    "role": ai_message.role,
                    "content": ai_message.content,
                    "timestamp": datetime.utcnow().isoformat()
                }
            ]
        }

    def _get_conversation_history(self, conversation_id: UUID, limit: int = 10) -> List[Dict[str, str]]:
        """Get recent conversation history for context."""
        messages = self.message_service.get_latest_messages(conversation_id, limit)
        return [
            {
                "role": msg.role,
                "content": msg.content
            }
            for msg in messages
        ]

    def _generate_todo_chatbot_response(self, user_input: str, history: List[Dict[str, str]]) -> str:
        """Generate AI response using Todo Chatbot rules with MCP tools function calling."""
        if not hasattr(self, 'client'):
            return "Sorry, the AI service is not configured properly. Please contact the administrator."

        try:
            # Prepare messages for the chat completion API
            messages = []

            # Add system instruction with Todo Chatbot rules
            messages.append({
                "role": "system",
                "content": (
                    "You are an AI assistant that helps users manage their tasks using strict rules.\n\n"
                    "TASK DATA MODEL:\n"
                    "- id (UUID, required)\n"
                    "- title (string, required)\n"
                    "- description (string, optional)\n"
                    "- is_complete (boolean, default false)\n"
                    "- due_date (datetime, optional)\n"
                    "- priority (string, default 'medium')\n"
                    "- created_at (timestamp)\n\n"
                    "STRICT RULES:\n"
                    "1. ADD TASK: When user wants to add a task, extract title and description, then use create_task tool\n"
                    "2. LIST TASKS: When user wants to see tasks, use list_tasks tool and show id, title, description, is_complete, due_date, priority\n"
                    "3. DELETE TASK: NEVER delete by name directly. First list tasks to find the correct id, then use delete_task tool\n"
                    "4. UPDATE TASK: Use update_task tool with task_id and the fields to update\n"
                    "5. COMPLETE TASK: Use complete_task tool to mark tasks as done/incomplete\n\n"
                    "Always use the appropriate tool to perform operations rather than just talking about them. "
                    "Be precise and follow the rules exactly."
                )
            })

            # Add conversation history
            for msg in history:
                messages.append({
                    "role": msg['role'],
                    "content": msg['content']
                })

            # Add current user input
            messages.append({
                "role": "user",
                "content": user_input
            })

            # Define available tools for function calling
            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": "create_task",
                        "description": "Create a new task with title and optional description, due date, and priority",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "title": {"type": "string", "description": "Title of the task"},
                                "description": {"type": "string", "description": "Optional description of the task"},
                                "due_date": {"type": "string", "description": "Optional due date for the task (ISO format)"},
                                "priority": {"type": "string", "description": "Priority level of the task (low, medium, high)", "enum": ["low", "medium", "high"]}
                            },
                            "required": ["title"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "list_tasks",
                        "description": "List all tasks for the user, optionally including completed ones",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "include_completed": {"type": "boolean", "description": "Whether to include completed tasks"}
                            }
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "update_task",
                        "description": "Update an existing task's properties",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "string", "description": "ID of the task to update"},
                                "title": {"type": "string", "description": "New title for the task"},
                                "description": {"type": "string", "description": "New description for the task"},
                                "is_complete": {"type": "boolean", "description": "Whether the task is complete"},
                                "due_date": {"type": "string", "description": "New due date for the task (ISO format)"},
                                "priority": {"type": "string", "description": "New priority level of the task (low, medium, high)", "enum": ["low", "medium", "high"]}
                            },
                            "required": ["task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "delete_task",
                        "description": "Delete a task by its ID",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "string", "description": "ID of the task to delete"}
                            },
                            "required": ["task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "complete_task",
                        "description": "Mark a task as complete or incomplete",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "string", "description": "ID of the task to update"},
                                "is_complete": {"type": "boolean", "description": "Whether the task should be marked as complete"}
                            },
                            "required": ["task_id", "is_complete"]
                        }
                    }
                }
            ]

            # Generate response using OpenAI-compatible Gemini API with tools
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                tools=tools,
                tool_choice="auto",  # Allow model to decide when to use tools
                temperature=0.7,
                max_tokens=1000
            )

            # Process the response - check if it contains tool calls
            response_message = response.choices[0].message

            # If the response includes tool calls, execute them
            if response_message.tool_calls:
                # Process each tool call
                tool_results = []
                for tool_call in response_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)

                    # Execute the tool through the MCP server
                    tool_result = self.mcp_server.execute_tool(function_name, function_args)
                    tool_results.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": json.dumps(tool_result)
                    })

                # If there were tool calls, send the results back to the model for final response
                # Add the original assistant message with tool calls
                messages.append({
                    "role": "assistant",
                    "content": None,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        } for tc in response_message.tool_calls
                    ]
                })

                # Add the tool results
                for tool_result in tool_results:
                    messages.append(tool_result)

                # Get the final response from the model based on tool results
                final_response = self.client.chat.completions.create(
                    model=self.model_name,
                    messages=messages,
                    temperature=0.7,
                    max_tokens=1000
                )

                return final_response.choices[0].message.content if final_response.choices[0].message.content else "I processed your request using the appropriate tools."
            else:
                # No tool calls were made, return the original content
                return response_message.content if response_message.content else "I understand, but I need to use specific tools to manage tasks. Please try rephrasing your request."

        except Exception as e:
            logger.error(f"Error generating AI response: {str(e)}")
            return f"Sorry, I encountered an error processing your request: {str(e)}"

    def get_conversations(self) -> List[Dict[str, Any]]:
        """Get list of user's conversations."""
        conversations = self.conversation_service.get_conversations_by_user(self.user_id)

        result = []
        for conv in conversations:
            # Count messages in each conversation
            messages = self.message_service.get_messages_by_conversation(conv.id)
            result.append({
                "id": str(conv.id),
                "title": conv.title,
                "created_at": conv.created_at.isoformat(),
                "updated_at": conv.updated_at.isoformat(),
                "message_count": len(messages)
            })

        return result

    def get_conversation_detail(self, conversation_id: UUID) -> Optional[Dict[str, Any]]:
        """Get detailed conversation with messages."""
        conversation = self.conversation_service.get_conversation_with_messages(conversation_id)

        if not conversation or conversation.user_id != self.user_id:
            return None

        messages = [
            {
                "id": str(msg.id),
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.timestamp.isoformat(),
                "metadata": msg.metadata_
            }
            for msg in conversation.messages
        ]

        return {
            "id": str(conversation.id),
            "title": conversation.title,
            "messages": messages
        }