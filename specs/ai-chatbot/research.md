# Research: AI Chatbot Integration

## Decision: MCP Server Implementation Approach
**Rationale**: Based on specification requirements (FR-013, FR-021-025), we need a Model Context Protocol (MCP) server to handle task operations separately from the AI agent. This ensures the agent never accesses the database directly and maintains stateless architecture.
**Alternatives considered**:
- Direct API calls from agent (rejected - violates FR-021)
- GraphQL endpoint for agent (rejected - adds complexity without benefit)

## Decision: AI Provider Selection
**Rationale**: Per clarifications (Q: What API key provider should be used for the chatbot? → A: Gemini API key instead of OpenAI API key), we'll use Google's Gemini API instead of OpenAI's API. We'll use the gemini-2.5-flash model for cost-effectiveness and performance.
**Alternatives considered**:
- OpenAI GPT models (rejected - specification mandates Gemini)
- Anthropic Claude (rejected - specification mandates Gemini)

## Decision: Frontend Chat Integration
**Rationale**: Will integrate OpenAI ChatKit into the existing Next.js application. The chat interface will be a new page under /chat that maintains the existing application layout and authentication.
**Alternatives considered**:
- Custom-built chat interface (rejected - ChatKit provides better UX out of box)
- Separate React application (rejected - adds complexity, breaks seamless experience)

## Decision: Conversation Storage Strategy
**Rationale**: Conversations will be stored in the existing PostgreSQL database with user isolation. Each conversation will have a user_id foreign key to maintain FR-008 (secure isolation) and FR-018 (user-scoped conversations).
**Alternatives considered**:
- Separate conversation database (rejected - adds complexity without benefit)
- External service like Redis (rejected - violates FR-007 persistence requirement)

## Decision: Authentication for Chat Endpoint
**Rationale**: The /api/{user_id}/chat endpoint will validate that the JWT token's user_id matches the path parameter (FR-016, FR-017). This maintains the existing authentication flow while adding the required validation.
**Alternatives considered**:
- Session-based auth (rejected - inconsistent with existing JWT approach)
- Separate auth mechanism (rejected - redundant with existing system)

## Decision: MCP Tool Design
**Rationale**: MCP tools will wrap existing task service functions to maintain FR-024 (MCP tools wrap existing task logic). Each tool will accept explicit user_id parameter (FR-026) and enforce user isolation.
**Alternatives considered**:
- Standalone tools without wrapping (rejected - violates FR-024)
- Direct database access in tools (rejected - violates FR-021)