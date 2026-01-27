from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import ForeignKey
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from uuid import UUID, uuid4
from enum import Enum

if TYPE_CHECKING:
    from .conversation import Conversation


class MessageRole(str, Enum):
    user = "user"
    assistant = "assistant"
    system = "system"


class MessageBase(SQLModel):
    """Base model for Message with shared attributes."""
    role: MessageRole
    content: str = Field(min_length=1)
    metadata_: Optional[str] = Field(default=None, sa_column_kwargs={"name": "metadata"})


class Message(MessageBase, table=True):
    """Message entity representing individual exchanges within a conversation."""
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    conversation_id: UUID = Field(foreign_key="conversation.id", index=True)  # Foreign key to conversation table
    timestamp: datetime = Field(default_factory=datetime.now)

    # Relationships
    conversation: "Conversation" = Relationship(back_populates="messages")


class MessageCreate(MessageBase):
    """Schema for creating a new message."""
    conversation_id: UUID


class MessageRead(MessageBase):
    """Schema for reading message data."""
    id: UUID
    conversation_id: UUID
    timestamp: datetime

    @classmethod
    def from_message(cls, message: "Message") -> 'MessageRead':
        """Convert a Message model to MessageRead schema."""
        return cls(
            id=message.id,
            conversation_id=message.conversation_id,
            role=message.role,
            content=message.content,
            timestamp=message.timestamp,
            metadata_=message.metadata_
        )


class MessageUpdate(SQLModel):
    """Schema for updating message data."""
    content: Optional[str] = Field(default=None, min_length=1)
    metadata_: Optional[str] = Field(default=None, sa_column_kwargs={"name": "metadata"})