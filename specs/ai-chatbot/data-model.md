# Data Model: AI Chatbot Integration

## Entities

### Conversation
Represents a single user's interaction thread with the AI assistant, including metadata and context (from spec key entities).

**Fields**:
- id: UUID (primary key, auto-generated)
- user_id: UUID (foreign key to user table, required, enforces FR-008)
- title: String (optional, max 200 chars, conversation title for UX)
- created_at: DateTime (timestamp, auto-generated)
- updated_at: DateTime (timestamp, auto-generated)
- metadata: JSON (optional, for storing conversation context)

**Relationships**:
- belongs to: User (via user_id)
- has many: Messages (one-to-many)

**Validation**:
- user_id must reference an existing user
- created_at and updated_at are automatically managed
- title is optional but if provided must be 1-200 characters

### Message
Individual exchanges within a conversation, containing user input and AI responses (from spec key entities).

**Fields**:
- id: UUID (primary key, auto-generated)
- conversation_id: UUID (foreign key to conversation table, required)
- role: String (required, enum: "user"|"assistant"|"system")
- content: Text (required, message content)
- timestamp: DateTime (timestamp, auto-generated)
- metadata: JSON (optional, for storing tool calls, etc.)

**Relationships**:
- belongs to: Conversation (via conversation_id)

**Validation**:
- conversation_id must reference an existing conversation
- role must be one of "user", "assistant", or "system"
- content must not be empty

### Task (Existing)
Represents a user's task entity with properties like title, description, due date, completion status, priority (from spec key entities). This is the existing model that will be used by the chatbot.

**Fields** (unchanged from existing model):
- id: UUID (primary key, auto-generated)
- user_id: UUID (foreign key to user table, required)
- title: String (required, 1-200 chars)
- description: String (optional, max 2000 chars)
- is_complete: Boolean (default False)
- created_at: DateTime (auto-generated)
- updated_at: DateTime (auto-generated)

**Relationships** (unchanged):
- belongs to: User (via user_id)

## State Transitions

### Message Role Transitions
- "user" → "assistant" (natural conversation flow)
- "system" → "assistant" or "user" (system-initiated prompts)

### Task State Transitions
- is_complete: False → True (via completion commands)
- is_complete: True → False (via uncompletion commands)
- title/description: editable (via update commands)

## Indexes

### Conversation
- idx_conversation_user_id: index on user_id for efficient user-scoped queries (enforces FR-018)

### Message
- idx_message_conversation_id: index on conversation_id for efficient conversation retrieval
- idx_message_timestamp: index on timestamp for chronological ordering

## Constraints

### User Isolation
- All queries must filter by user_id to ensure FR-008 (secure isolation)
- Cross-user data access must be prevented at the application level

### Data Integrity
- Referential integrity enforced through foreign key constraints
- Conversation and Message records cascade delete when User is deleted
- Message records cascade delete when Conversation is deleted