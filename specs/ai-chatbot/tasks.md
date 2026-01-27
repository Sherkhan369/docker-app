# Task Breakdown: AI Chatbot Integration

## Feature Overview
- **Feature**: AI Chatbot Integration (Phase III)
- **Branch**: `001-ai-chatbot`
- **Spec**: [specs/ai-chatbot/spec.md](../ai-chatbot/spec.md)
- **Plan**: [specs/ai-chatbot/plan.md](../ai-chatbot/plan.md)

## Dependencies
- Backend: FastAPI + SQLModel + JWT Auth (Phase II complete)
- Frontend: Next.js + Auth (Phase II complete)
- Database: PostgreSQL with User/Task models (Phase II complete)

## User Stories Priority Order
1. **US1** - Natural Language Task Management (Priority: P1)
2. **US2** - Persistent Conversation Context (Priority: P2)
3. **US3** - Secure Multi-User Isolation (Priority: P3)

## Implementation Strategy
- **MVP Scope**: US1 (Natural Language Task Management) with minimal conversation persistence
- **Incremental Delivery**: Complete US1 → Add US2 → Add US3 → Polish

---

## Phase 1: Setup Tasks

### Goal
Initialize project structure and dependencies for AI chatbot implementation

- [X] T001 Create backend models for Conversation and Message entities in `backend/src/models/conversation.py`
- [X] T002 Create backend models for Message entity in `backend/src/models/message.py`
- [X] T003 Install OpenAI Agents SDK and AsyncOpenAI packages in backend: `pip install openai-agents openai python-dotenv`
- [X] T004 [P] Install OpenAI ChatKit dependencies in frontend: `npm install @openai/chatkit-react`
- [X] T005 Add Gemini API environment variables to backend config using dotenv in `backend/src/config.py`
- [X] T006 Create Gemini API client configuration using AsyncOpenAI with base_url in `backend/src/services/chat_service.py`
- [X] T007 [P] Create frontend ChatInterface component in `frontend/src/components/ChatInterface.tsx`

## Phase 2: Foundational Tasks

### Goal
Establish core infrastructure needed by all user stories

- [X] T011 Create conversation service in `backend/src/services/conversation_service.py`
- [X] T012 Create message service in `backend/src/services/message_service.py`
- [X] T013 [P] Set up MCP server structure in `backend/src/mcp_server/server.py`
- [X] T014 [P] Create MCP tools service in `backend/src/services/mcp_tools_service.py`
- [X] T015 Configure database migrations for new Conversation/Message tables
- [X] T016 [P] Create frontend chat API client in `frontend/src/services/chatApi.ts`
- [X] T017 Create frontend chat page layout in `frontend/src/app/chat/layout.tsx`
- [X] T018 Create frontend chat page in `frontend/src/app/chat/page.tsx`

---

## Phase 3: [US1] Natural Language Task Management

### Goal
Enable users to manage tasks using natural language conversations with an AI assistant

### Independent Test Criteria
Can be fully tested by having a user engage in a conversation to create, read, update, complete, and delete tasks using natural language, delivering immediate value over traditional task management.

- [X] T020 [P] [US1] Create task-add MCP tool in `backend/src/mcp_server/tools/task_add_tool.py`
- [X] T021 [P] [US1] Create task-list MCP tool in `backend/src/mcp_server/tools/task_list_tool.py`
- [X] T022 [P] [US1] Create task-update MCP tool in `backend/src/mcp_server/tools/task_update_tool.py`
- [X] T023 [P] [US1] Create task-complete MCP tool in `backend/src/mcp_server/tools/task_complete_tool.py`
- [X] T024 [P] [US1] Create task-delete MCP tool in `backend/src/mcp_server/tools/task_delete_tool.py`
- [X] T025 [US1] Create chat API router in `backend/src/api/chat_router.py`
- [X] T026 [US1] Implement POST /api/v1/users/{user_id}/chat endpoint with JWT validation
- [X] T027 [US1] Integrate OpenAI Agent with MCP tools in chat service using OpenAIChatCompletionsModel
- [X] T028 [US1] Implement natural language processing for task commands
- [X] T029 [P] [US1] Create ChatMessage component in `frontend/src/components/ChatMessage.tsx`
- [X] T030 [P] [US1] Create TaskDisplay component in `frontend/src/components/TaskDisplay.tsx`
- [X] T031 [US1] Connect frontend chat interface to backend API
- [X] T032 [US1] Test user story acceptance: "Add a task to buy groceries" → creates task
- [X] T033 [US1] Test user story acceptance: "Show me my tasks for today" → displays tasks
- [X] T034 [US1] Test user story acceptance: "Mark grocery shopping as complete" → marks task complete
- [X] T035 [US1] Test user story acceptance: "Delete the meeting preparation task" → deletes task

## Phase 4: [US2] Persistent Conversation Context

### Goal
Allow users to continue conversations with the AI assistant across sessions, maintaining context about their tasks and preferences

### Independent Test Criteria
Can be fully tested by starting a conversation, ending the session, and resuming the conversation to verify that context is maintained.

- [X] T040 [US2] Enhance conversation model with metadata field for context
- [X] T041 [US2] Implement conversation history reconstruction in chat service
- [X] T042 [US2] Add conversation listing endpoint GET /api/v1/users/{user_id}/conversations
- [X] T043 [US2] Add conversation detail endpoint GET /api/v1/users/{user_id}/conversations/{conversation_id}
- [X] T044 [P] [US2] Create conversation persistence logic in conversation service
- [X] T045 [US2] Implement conversation context serialization/deserialization
- [X] T046 [P] [US2] Update chat interface to show conversation history
- [X] T047 [US2] Add conversation switching functionality in frontend
- [X] T048 [US2] Test user story acceptance: Resume conversation after break → continue seamlessly
- [X] T049 [US2] Test user story acceptance: Resume conversation → preferences remembered

## Phase 5: [US3] Secure Multi-User Isolation

### Goal
Ensure multiple users can interact with the chatbot simultaneously without seeing each other's tasks or conversations

### Independent Test Criteria
Can be tested by having multiple users interact with the system simultaneously and verifying that each user only sees their own data.

- [X] T050 [US3] Implement user isolation in conversation queries (user_id filters)
- [X] T051 [US3] Add user_id validation in all chat endpoints to match JWT
- [X] T052 [US3] Verify task operations respect user boundaries in MCP tools
- [X] T053 [US3] Add comprehensive authorization checks for conversation access
- [X] T054 [P] [US3] Implement user-scoped conversation queries in frontend
- [X] T055 [US3] Add audit logging for chat access in audit service
- [X] T056 [US3] Test user story acceptance: User A creates task → User B cannot see it
- [X] T057 [US3] Test user story acceptance: User A queries tasks → Only User A's tasks returned

---

## Phase 6: Polish & Cross-Cutting Concerns

### Goal
Address edge cases, error handling, and performance optimizations

- [X] T060 Implement error handling for ambiguous natural language (FR-012)
- [X] T061 Add graceful handling for missing tasks (FR-027)
- [X] T062 Implement clarification requests for invalid input (FR-028)
- [X] T063 Add rate limiting to chat endpoints
- [X] T064 Implement caching for conversation history
- [X] T065 Add comprehensive logging for debugging
- [X] T066 Add performance monitoring for chat response times
- [X] T067 Create API documentation for chat endpoints
- [X] T068 Add unit tests for all new services
- [X] T069 Add integration tests for chat functionality
- [X] T070 Update frontend error handling and loading states

---

## Dependency Graph

```
Setup Tasks (T001-T007) → Foundational Tasks (T011-T018) → US1 Tasks (T020-T035) → US2 Tasks (T040-T049) → US3 Tasks (T050-T057) → Polish Tasks (T060-T070)
```

## Parallel Execution Opportunities

**Within US1** (Natural Language Task Management):
- T020-T024: MCP tools can be developed in parallel (different files, same team member)
- T029-T030: Frontend components can be developed in parallel (different files, same team member)

**Within US2** (Persistent Conversation Context):
- T040, T044: Model and service enhancements can be done in parallel
- T046, T047: Frontend features can be developed in parallel

**Within US3** (Secure Multi-User Isolation):
- T050-T052: Backend authorization can be done in parallel with frontend changes T054

## MVP Scope Recommendation

**MVP = T001-T035**: Complete US1 with minimal conversation persistence. This delivers core value of natural language task management while keeping scope manageable.