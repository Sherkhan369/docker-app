# Implementation Plan: AI Chatbot Integration

**Branch**: `001-ai-chatbot` | **Date**: 2026-01-21 | **Spec**: [specs/ai-chatbot/spec.md](../ai-chatbot/spec.md)

**Input**: Feature specification from `/specs/[001-ai-chatbot]/spec.md`

## Summary

Implement an AI-powered chatbot that integrates with the existing full-stack Todo web application to manage tasks using natural language via MCP tools. The solution will include a stateless chat API, conversation persistence, MCP server with task operation tools, and natural language processing for task management commands. This extends the existing Phase II implementation without modifying existing functionality.

## Technical Context

**Language/Version**: Python 3.11 (backend), TypeScript/JavaScript (frontend)
**Primary Dependencies**: FastAPI, SQLModel, Better Auth, OpenAI Agents SDK, MCP SDK, OpenAI ChatKit, Google Gemini API
**Storage**: Neon Serverless PostgreSQL (leveraging existing from Phase II)
**Testing**: pytest for backend, Jest for frontend
**Target Platform**: Linux server, Web browsers
**Project Type**: Web application (extension of existing structure)
**Performance Goals**: <3 seconds response time for 95% of interactions (as per SC-002)
**Constraints**: <200ms p95 for API calls, stateless server design, user-isolated conversations (as per FR-019, FR-020)
**Scale/Scope**: Up to 100 concurrent users managing tasks through chatbot (as per SC-007)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ **Phase III Compliance**: Implementation follows Phase III requirements for AI Chatbot
- ✅ **Technology Stack Continuity**: Uses OpenAI ChatKit, OpenAI Agents SDK, MCP tools as specified in constitution
- ✅ **Multi-Phase Evolution**: Builds on existing Phase II foundation without breaking changes
- ✅ **Single-Feature Scope**: Focused solely on AI chatbot integration
- ✅ **Clean Code & Readability**: Will follow clean code principles with meaningful names

## Project Structure

### Documentation (this feature)

```text
specs/ai-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── conversation.py      # Conversation entity model (NEW)
│   │   ├── message.py          # Message entity model (NEW)
│   │   └── __init__.py
│   ├── services/
│   │   ├── chat_service.py     # Chat processing logic (NEW)
│   │   ├── conversation_service.py # Conversation management (NEW)
│   │   └── mcp_tools_service.py # MCP tools implementation (NEW)
│   ├── api/
│   │   ├── chat_router.py      # Chat API endpoints (NEW)
│   │   └── mcp_router.py       # MCP server endpoints (NEW)
│   ├── auth/                   # JWT middleware (EXISTING - no changes)
│   ├── database/               # DB connection (EXISTING - no changes)
│   └── mcp_server/             # MCP server implementation (NEW)
│       ├── server.py           # Main MCP server
│       ├── tools/              # Individual MCP tools
│       │   ├── task_add_tool.py
│       │   ├── task_list_tool.py
│       │   ├── task_update_tool.py
│       │   ├── task_complete_tool.py
│       │   └── task_delete_tool.py
│       └── protocol.py         # MCP protocol handlers
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── components/
│   │   ├── ChatInterface.tsx   # Main chat UI component (NEW)
│   │   ├── ChatMessage.tsx     # Individual message display (NEW)
│   │   └── TaskDisplay.tsx     # Task visualization in chat (NEW)
│   ├── services/
│   │   ├── chatApi.ts          # Chat API client (NEW)
│   │   └── authService.ts      # Auth integration (EXISTING - no changes)
│   ├── lib/
│   │   └── mcpClient.ts        # MCP client utilities (NEW)
│   └── app/
│       └── chat/
│           ├── page.tsx        # Chat page (NEW)
│           └── layout.tsx      # Chat layout (NEW)
└── tests/
    ├── unit/
    └── integration/
```

**Structure Decision**: Web application structure extending the existing Phase II implementation. Backend components added to support chat API and MCP server, frontend components added for chat interface integration. No changes to existing Phase II functionality.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| MCP Server Complexity | Required by specification for proper AI agent integration (FR-013) | Direct API calls would bypass stateless requirement and violate FR-021 |
| Separate MCP tools | Needed to maintain separation between agent and DB (FR-021, FR-022) | Direct DB access violates constraint FR-021 |