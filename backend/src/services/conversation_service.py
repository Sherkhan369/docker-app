from typing import List, Optional
from sqlmodel import Session, select
from uuid import UUID
from datetime import datetime

from ..models.conversation import Conversation, ConversationCreate, ConversationUpdate
from ..models.message import Message


class ConversationService:
    """Service for managing conversations with the AI assistant."""

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_conversation(self, conversation_data: ConversationCreate) -> Conversation:
        """Create a new conversation."""
        conversation = Conversation.model_validate(conversation_data)
        self.db_session.add(conversation)
        self.db_session.commit()
        self.db_session.refresh(conversation)
        return conversation

    def get_conversation_by_id(self, conversation_id: UUID) -> Optional[Conversation]:
        """Get a conversation by its ID."""
        statement = select(Conversation).where(Conversation.id == conversation_id)
        return self.db_session.exec(statement).first()

    def get_conversations_by_user(self, user_id: UUID) -> List[Conversation]:
        """Get all conversations for a specific user."""
        statement = select(Conversation).where(Conversation.user_id == user_id)
        return self.db_session.exec(statement).all()

    def update_conversation(self, conversation_id: UUID, update_data: ConversationUpdate) -> Optional[Conversation]:
        """Update a conversation."""
        conversation = self.get_conversation_by_id(conversation_id)
        if not conversation:
            return None

        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(conversation, key, value)

        # Update the updated_at timestamp
        conversation.updated_at = datetime.utcnow()

        self.db_session.add(conversation)
        self.db_session.commit()
        self.db_session.refresh(conversation)
        return conversation

    def delete_conversation(self, conversation_id: UUID) -> bool:
        """Delete a conversation."""
        conversation = self.get_conversation_by_id(conversation_id)
        if not conversation:
            return False

        self.db_session.delete(conversation)
        self.db_session.commit()
        return True

    def get_conversation_with_messages(self, conversation_id: UUID) -> Optional[Conversation]:
        """Get a conversation with its messages."""
        statement = select(Conversation).where(Conversation.id == conversation_id)
        conversation = self.db_session.exec(statement).first()

        if conversation:
            # Load messages separately to ensure relationship is populated
            message_statement = select(Message).where(
                Message.conversation_id == conversation_id
            ).order_by(Message.timestamp)
            messages = self.db_session.exec(message_statement).all()
            conversation.messages = messages

        return conversation