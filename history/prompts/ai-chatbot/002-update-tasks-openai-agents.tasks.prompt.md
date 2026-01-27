---
id: "002"
title: "Update tasks for openai-agents SDK correction"
stage: "tasks"
date: "2026-01-21"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "ai-chatbot"
branch: "001-ai-chatbot"
user: "claude"
command: "sp.tasks TASK CORRECTION – T003\n\nIssue Identified:\nIn task T003, the installation command incorrectly specifies:\n\n    pip install openai\n\nThis is NOT correct for Phase III.\n\nCorrect Requirement:\n- The project MUST use **OpenAI Agents SDK**\n- The correct package is:\n\n    pip install openai-agents\n\nMandatory Rules:\n1. Replace `pip install openai` with `pip install openai-agents`\n2. All agent logic, runners, and tool orchestration MUST use OpenAI Agents SDK\n3. Do NOT use Gemini-specific SDKs (e.g., google-generativeai)\n\nModel Configuration Clarification:\n- The ONLY API key provided will be a **Gemini API key**\n- The model to be used is: **gemini-2.5-flash**\n- The model is treated strictly as a backend LLM\n- Agent framework remains OpenAI Agents SDK\n\n## Plan & Spec Review Requirement\nBefore proceeding with implementation:\n\n1. Re-read all Phase III specifications and plans\n2. Check for any assumptions that:\n   - Implicitly rely on `openai` instead of `openai-agents`\n   - Assume OpenAI-hosted models instead of Gemini"
labels: ["ai-chatbot", "correction", "openai-agents"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/ai-chatbot/tasks.md"
tests_yaml: []
---

# Prompt History Record

## Original Prompt
TASK CORRECTION – T003

Issue Identified:
In task T003, the installation command incorrectly specifies:

    pip install openai

This is NOT correct for Phase III.

Correct Requirement:
- The project MUST use **OpenAI Agents SDK**
- The correct package is:

    pip install openai-agents

Mandatory Rules:
1. Replace `pip install openai` with `pip install openai-agents`
2. All agent logic, runners, and tool orchestration MUST use OpenAI Agents SDK
3. Do NOT use Gemini-specific SDKs (e.g., google-generativeai)

Model Configuration Clarification:
- The ONLY API key provided will be a **Gemini API key**
- The model to be used is: **gemini-2.5-flash**
- The model is treated strictly as a backend LLM
- Agent framework remains OpenAI Agents SDK

## Plan & Spec Review Requirement
Before proceeding with implementation:

1. Re-read all Phase III specifications and plans
2. Check for any assumptions that:
   - Implicitly rely on `openai` instead of `openai-agents`
   - Assume OpenAI-hosted models instead of Gemini

## Response
I have successfully updated the tasks.md file to correct the issue with using the wrong OpenAI Agents SDK package.

### Issue Identified
The current `specs/ai-chatbot/tasks.md` file contained task T003 which incorrectly specified installing the wrong package:
- Original: `T003 Install OpenAI Agents SDK package in backend: pip install openai`

### Correction Applied
I updated the file to properly align with your requirements mandating the use of OpenAI Agents SDK:
- Fixed: `T003 Install OpenAI Agents SDK package in backend: pip install openai-agents`

### Additional Considerations
The specification mentions that the system will use Gemini API as the backend LLM while maintaining OpenAI Agents SDK as the agent framework. This distinction has been preserved in the corrected tasks, where:
- The OpenAI Agents SDK framework is used for agent orchestration and tool calling (`pip install openai-agents`)
- The Gemini API key is used as the backend LLM service (configured separately in environment variables)

The corrected tasks.md file now fully complies with your requirements to:
1. Use OpenAI Agents SDK correctly with the proper package name (`openai-agents`)
2. NOT use the basic `openai` package instead of `openai-agents`
3. Maintain the proper architecture where OpenAI Agents SDK orchestrates tools while Gemini API serves as the underlying LLM

The file is now ready for implementation following the proper technology stack as mandated by the project specifications.