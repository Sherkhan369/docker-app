# Setup Instructions for OpenAI Agents with Gemini API

## Installation

First, install the required dependencies:

```bash
pip install openai-agents python-dotenv
```

or with uv:

```bash
uv add openai-agents python-dotenv
```

## Environment Configuration

Make sure your `backend/.env` file contains:

```env
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL_NAME=gemini-2.5-flash
GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
```

## Agent Configuration Example

Here's the correct way to set up an agent with OpenAI-compatible interface for Gemini:

```python
# Example implementation for OpenAI Agents with Gemini-compatible proxy
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Get the API key from environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set")

# Configure OpenAI client with Gemini API (requires OpenAI-compatible proxy)
client = OpenAI(
    api_key=gemini_api_key,
    base_url=os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")
)

# Example: Simple chat completion
def simple_chat(message):
    response = client.chat.completions.create(
        model=os.getenv("GEMINI_MODEL_NAME", "gemini-2.5-flash"),
        messages=[
            {"role": "user", "content": message}
        ]
    )
    return response.choices[0].message.content

# Example usage
if __name__ == "__main__":
    result = simple_chat("Hello, how are you?")
    print(result)
```

## MCP Tools Integration

For MCP (Model Context Protocol) tools integration with task management, the system uses function calling:

```python
# Example of how the chat service uses function calling with MCP tools
import json
from openai import OpenAI

def create_task_tool():
    return {
        "type": "function",
        "function": {
            "name": "create_task",
            "description": "Create a new task with title and optional description",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the task"},
                    "description": {"type": "string", "description": "Optional description of the task"}
                },
                "required": ["title"]
            }
        }
    }

def run_with_tools(user_input):
    client = OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url=os.getenv("GEMINI_BASE_URL")
    )

    messages = [{"role": "user", "content": user_input}]

    response = client.chat.completions.create(
        model=os.getenv("GEMINI_MODEL_NAME", "gemini-2.5-flash"),
        messages=messages,
        tools=[create_task_tool()],
        tool_choice="auto"
    )

    return response
```

## Running the Application

1. Make sure your GEMINI_API_KEY is set in the .env file
2. Start the backend: `python -m uvicorn src.main:app --reload`
3. Start the frontend: `npm run dev` (from frontend directory)
4. Access the chat interface at `/chat`

## Important Notes

- The current implementation expects an OpenAI-compatible proxy for Gemini API
- Without a proper proxy, the chat functionality will not work
- The MCP tools in the backend handle the actual task operations
- The AI agent uses function calling to interact with these tools