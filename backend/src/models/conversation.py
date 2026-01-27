from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import ForeignKey
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from uuid import UUID, uuid4
import json

if TYPE_CHECKING:
    from .message import Message


class ConversationBase(SQLModel):
    """Base model for Conversation with shared attributes."""
    title: Optional[str] = Field(default=None, max_length=200)
    metadata_: Optional[str] = Field(default=None, sa_column_kwargs={"name": "metadata"})


class Conversation(ConversationBase, table=True):
    """Conversation entity representing a single user's interaction thread with the AI assistant."""
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)  # Foreign key to user table
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    # Relationships
    messages: list["Message"] = Relationship(back_populates="conversation")


class ConversationCreate(ConversationBase):
    """Schema for creating a new conversation."""
    user_id: UUID


class ConversationRead(ConversationBase):
    """Schema for reading conversation data."""
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime
    message_count: int = 0  # Computed field for number of messages

    @classmethod
    def from_conversation(cls, conversation: Conversation) -> 'ConversationRead':
        """Convert a Conversation model to ConversationRead schema."""
        return cls(
            id=conversation.id,
            user_id=conversation.user_id,
            title=conversation.title,
            created_at=conversation.created_at,
            updated_at=conversation.updated_at,
            metadata_=conversation.metadata_,
            message_count=len(conversation.messages)
        )


class ConversationUpdate(SQLModel):
    """Schema for updating conversation data."""
    title: Optional[str] = Field(default=None, max_length=200)
    metadata_: Optional[str] = Field(default=None, sa_column_kwargs={"name": "metadata"})