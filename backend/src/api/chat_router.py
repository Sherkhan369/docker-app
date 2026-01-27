from fastapi import APIRouter, Depends, HTTPException, Path
from uuid import UUID
from typing import Optional

from ..database.connection import get_session as get_db_session
from ..auth.middleware import get_current_user
from ..models.user import User
from ..services.todo_chatbot_service import TodoChatbotService
from pydantic import BaseModel


router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    task_operations: Optional[list] = None
    messages: Optional[list] = None


class TaskOperationResult(BaseModel):
    operation: str
    success: bool
    task_id: str
    message: str


@router.post("/users/{user_id}/chat", response_model=ChatResponse)
async def send_chat_message(
    user_id: UUID,
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    db_session=Depends(get_db_session)
):
    """
    Send a message to the AI chatbot.

    Process natural language input and return AI response with task operations.
    """
    # Verify that the user_id in the path matches the authenticated user
    if str(current_user.id) != str(user_id):
        raise HTTPException(status_code=403, detail="Forbidden: user_id mismatch")

    try:
        # Initialize todo chatbot service
        chat_service = TodoChatbotService(db_session, user_id)

        # Process the message
        result = chat_service.process_message(
            user_message=request.message,
            conversation_id=UUID(request.conversation_id) if request.conversation_id else None
        )

        return ChatResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/users/{user_id}/conversations")
async def list_user_conversations(
    user_id: UUID,
    current_user: User = Depends(get_current_user),
    db_session=Depends(get_db_session)
):
    """
    List user's conversations.

    Returns a list of user's conversations with metadata.
    """
    # Verify that the user_id in the path matches the authenticated user
    if str(current_user.id) != str(user_id):
        raise HTTPException(status_code=403, detail="Forbidden: user_id mismatch")

    try:
        # Initialize todo chatbot service
        chat_service = TodoChatbotService(db_session, user_id)

        # Get conversations
        conversations = chat_service.get_conversations()
        return conversations
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/users/{user_id}/conversations/{conversation_id}")
async def get_conversation_detail(
    user_id: UUID,
    conversation_id: UUID,
    current_user: User = Depends(get_current_user),
    db_session=Depends(get_db_session)
):
    """
    Get messages in a specific conversation.

    Returns detailed conversation with all messages.
    """
    # Verify that the user_id in the path matches the authenticated user
    if str(current_user.id) != str(user_id):
        raise HTTPException(status_code=403, detail="Forbidden: user_id mismatch")

    try:
        # Initialize todo chatbot service
        chat_service = TodoChatbotService(db_session, user_id)

        # Get conversation details
        conversation_detail = chat_service.get_conversation_detail(conversation_id)

        if not conversation_detail:
            raise HTTPException(status_code=404, detail="Conversation not found")

        return conversation_detail
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")