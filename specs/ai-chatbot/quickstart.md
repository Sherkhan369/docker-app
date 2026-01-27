# Quickstart: AI Chatbot Integration

## Prerequisites

- Python 3.11+ (for backend)
- Node.js 18+ and npm (for frontend)
- PostgreSQL database (Neon Serverless - existing from Phase II)
- Gemini API key
- Existing Phase II backend running

## Setup

### 1. Environment Variables

Add to your `.env` file:

```bash
# Gemini API
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL_NAME=gemini-2.5-flash

# Backend (if not already set from Phase II)
DATABASE_URL=postgresql://...
JWT_SECRET_KEY=...
ACCESS_TOKEN_EXPIRE_MINUTES=...

# Frontend
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_GEMINI_API_KEY=your_gemini_api_key_here
```

### 2. Backend Installation

```bash
# Navigate to backend directory
cd backend

# Install dependencies (if not already done from Phase II)
pip install -e .

# Install additional dependencies for AI chatbot
pip install google-generativeai python-multipart
```

### 3. Frontend Installation

```bash
# Navigate to frontend directory
cd frontend

# Install additional dependencies for chat interface
npm install @chatscope/chat-ui-kit-react @chatscope/chat-ui-kit-styles
```

## Running the Application

### 1. Start the Backend

```bash
# From the backend directory
cd backend
uvicorn src.main:app --reload --port 8000
```

### 2. Start the MCP Server (in separate terminal)

```bash
# From the backend directory
cd backend
python -m src.mcp_server.server
```

### 3. Start the Frontend

```bash
# From the frontend directory
cd frontend
npm run dev
```

## API Endpoints

### Chat API
- `POST /api/v1/users/{user_id}/chat` - Send message to AI chatbot
- Headers required: `Authorization: Bearer {jwt_token}`
- Path parameter: `{user_id}` must match JWT token's user_id

### MCP Server (internal)
- `POST /mcp/tools/task-add` - Add task via MCP
- `POST /mcp/tools/task-list` - List tasks via MCP
- `POST /mcp/tools/task-update` - Update task via MCP
- `POST /mcp/tools/task-complete` - Complete task via MCP
- `POST /mcp/tools/task-delete` - Delete task via MCP

## Usage

1. Register/login to the application
2. Navigate to `/chat` page
3. Interact with the chatbot using natural language:
   - "Add a task to buy groceries" (creates a new task)
   - "Show me my tasks" (lists current tasks)
   - "Mark task 'buy groceries' as complete" (completes a task)
   - "Delete the meeting prep task" (deletes a task)

## Development

### Adding New MCP Tools

1. Create a new tool file in `backend/src/mcp_server/tools/`
2. Implement the tool following the existing pattern
3. Register the tool in the MCP server configuration

### Modifying Chat Behavior

1. Update the prompt engineering in `backend/src/services/chat_service.py`
2. Adjust the MCP tool orchestration as needed
3. Test with various natural language inputs