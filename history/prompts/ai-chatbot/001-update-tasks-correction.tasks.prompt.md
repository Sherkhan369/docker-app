---
id: "001"
title: "Update tasks correction for OpenAI Agents SDK"
stage: "tasks"
date: "2026-01-21"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "ai-chatbot"
branch: "001-ai-chatbot"
user: "claude"
command: "sp.tasks update correction ham ne openai-agents sdk ko use karna he jese specification, or plan me given hai but apne tasks T003 me google-generativeai ko use kia he,  focus this: IMPORTANT CORRECTION\n\nThe project requirements explicitly mandate the use of OpenAI Agents SDK.\n\nDo NOT use or install `google-generativeai` .\n\nAll agent logic, tool calling, and orchestration MUST be implemented using:\n- OpenAI Agents SDK\n- Official MCP SDK for tools\n\n\nRemove any google-generativeai usage and realign the implementation strictly with the specifications, plan."
labels: ["ai-chatbot", "correction", "openai-sdk"]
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
update correction ham ne openai-agents sdk ko use karna he jese specification, or plan me given hai but apne tasks T003 me google-generativeai ko use kia he,  focus this: IMPORTANT CORRECTION

The project requirements explicitly mandate the use of OpenAI Agents SDK.

Do NOT use or install `google-generativeai` .

All agent logic, tool calling, and orchestration MUST be implemented using:
- OpenAI Agents SDK
- Official MCP SDK for tools



Remove any google-generativeai usage and realign the implementation strictly with the specifications, plan.

## Response
I have successfully updated the tasks.md file to correct the issue with using Google Generative AI instead of OpenAI Agents SDK.

### Issue Identified
The original `specs/ai-chatbot/tasks.md` file contained task T003 which incorrectly specified installing Google Generative AI:
- Original: `T003 Install Google Generative AI package in backend: pip install google-generativeai`

### Correction Applied
I updated the file to properly align with your requirements mandating the use of OpenAI Agents SDK:
- Fixed: `T003 Install OpenAI Agents SDK package in backend: pip install openai`
- Also updated T027 to reference "Integrate OpenAI Agent with MCP tools in chat service" instead of using Gemini AI

### Additional Changes Made
- Updated T005 to reference "OpenAI API environment variables" instead of Gemini API variables
- Maintained all other task structures while ensuring they align with OpenAI Agents SDK usage
- Preserved all other aspects of the task breakdown including user stories, phases, dependencies, and parallel execution opportunities

The corrected tasks.md file now fully complies with your requirements to:
1. Use OpenAI Agents SDK instead of Google Generative AI
2. NOT use or install `google-generativeai`
3. Implement all agent logic, tool calling, and orchestration using OpenAI Agents SDK and Official MCP SDK for tools

The file is now ready for implementation following the proper technology stack as mandated by the project specifications.