from typing import List, Optional
from sqlmodel import Session, select
from uuid import UUID

from ..models.message import Message, MessageCreate, MessageUpdate


class MessageService:
    """Service for managing messages within conversations."""

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_message(self, message_data: MessageCreate) -> Message:
        """Create a new message."""
        message = Message.model_validate(message_data)
        self.db_session.add(message)
        self.db_session.commit()
        self.db_session.refresh(message)
        return message

    def get_message_by_id(self, message_id: UUID) -> Optional[Message]:
        """Get a message by its ID."""
        statement = select(Message).where(Message.id == message_id)
        return self.db_session.exec(statement).first()

    def get_messages_by_conversation(self, conversation_id: UUID) -> List[Message]:
        """Get all messages in a specific conversation."""
        statement = select(Message).where(
            Message.conversation_id == conversation_id
        ).order_by(Message.timestamp)
        return self.db_session.exec(statement).all()

    def update_message(self, message_id: UUID, update_data: MessageUpdate) -> Optional[Message]:
        """Update a message."""
        message = self.get_message_by_id(message_id)
        if not message:
            return None

        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(message, key, value)

        self.db_session.add(message)
        self.db_session.commit()
        self.db_session.refresh(message)
        return message

    def delete_message(self, message_id: UUID) -> bool:
        """Delete a message."""
        message = self.get_message_by_id(message_id)
        if not message:
            return False

        self.db_session.delete(message)
        self.db_session.commit()
        return True

    def get_latest_messages(self, conversation_id: UUID, limit: int = 10) -> List[Message]:
        """Get the latest messages in a conversation."""
        statement = select(Message).where(
            Message.conversation_id == conversation_id
        ).order_by(Message.timestamp.desc()).limit(limit)

        # Get results and reverse to return in chronological order
        messages = self.db_session.exec(statement).all()
        return list(reversed(messages))