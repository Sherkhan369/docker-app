from openai import OpenAI
from typing import Dict, Any, Optional, List
from uuid import UUID
import json
import logging
from datetime import datetime

from ..models.conversation import Conversation, ConversationCreate
from ..models.message import Message, MessageCreate
from ..services.conversation_service import ConversationService
from ..services.message_service import MessageService
from ..config import settings
from ..mcp_server.server import get_mcp_server


logger = logging.getLogger(__name__)


class ChatService:
    """Service for handling chat interactions with the AI assistant."""

    def __init__(self, db_session, user_id: UUID):
        self.db_session = db_session
        self.user_id = user_id
        self.conversation_service = ConversationService(db_session)
        self.message_service = MessageService(db_session)

        # Initialize MCP server with user context
        # Note: The MCP tools will create their own sessions for each operation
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
        Process a user message and return the AI response.

        Args:
            user_message: The message from the user
            conversation_id: Optional existing conversation ID, or new one will be created

        Returns:
            Dictionary containing response, conversation_id, and task operations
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

        # Generate AI response using Gemini
        ai_response = self._generate_ai_response(user_message, conversation_history)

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

        # Extract task operations from the AI response if any
        task_operations = self._extract_task_operations(ai_response)

        return {
            "response": ai_response,
            "conversation_id": str(conversation.id),
            "task_operations": task_operations,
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

    def _generate_ai_response(self, user_input: str, history: List[Dict[str, str]]) -> str:
        """Generate AI response using OpenAI client with Gemini API and MCP tools function calling."""
        if not hasattr(self, 'client'):
            return "Sorry, the AI service is not configured properly. Please contact the administrator."

        try:
            # Prepare messages for the chat completion API
            messages = []

            # Add system instruction with available tools
            messages.append({
                "role": "system",
                "content": (
                    "You are an AI assistant that helps users manage their tasks. "
                    "Users will ask you to create, read, update, complete, or delete tasks. "
                    "You have access to specific tools to perform these operations. "
                    "When a user asks to create, list, update, complete, or delete tasks, "
                    "use the appropriate tool to perform the operation. "
                    "Always use the tools rather than just talking about them. "
                    "Be helpful and provide clear responses based on tool results."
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
                        "description": "Create a new task with title and optional description",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "title": {"type": "string", "description": "Title of the task"},
                                "description": {"type": "string", "description": "Optional description of the task"}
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
                                "is_complete": {"type": "boolean", "description": "Whether the task is complete"}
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

    def _extract_task_operations(self, ai_response: str) -> List[Dict[str, Any]]:
        """
        Extract task operations from AI response.
        This is a simplified extraction - in a real implementation,
        this would be more sophisticated and integrated with actual task operations.
        """
        # This would normally parse the AI's response for task operation indicators
        # For now, returning an empty list - actual operations would come from MCP tools
        return []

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