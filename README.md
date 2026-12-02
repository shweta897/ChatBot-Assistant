# ChatBot-Assistant

ChatBot-Assistant is a command-line AI chatbot that uses the OpenAI Chat Completions API. It maintains separate conversation memory for each user ID, keeps recent messages available for context, and summarizes older messages when the configured memory threshold is reached.

## Features

- Interactive terminal-based chat
- Conversation memory linked to a user ID
- Separate in-memory history and summary for each user
- Automatic summarization of older conversations
- Configurable recent-history and summarization thresholds
- Current summary and recent history displayed after every response
- Setup and chat error handling

## How It Works
The application creates a separate memory state for each user ID, adds the query and response to that user's history, and sends the summary plus recent messages to the configured OpenAI model. Memory is summarized when the configured threshold is exceeded.

Enter `exit` or `quit` to end the chat.

## Project Structure

```text
ChatBot-Assistant/
|-- config/
|   `-- config.yaml
|-- src/
|   |-- build_context.py
|   |-- chat_processor.py
|   |-- config_loader.py
|   |-- get_llm_response.py
|   |-- get_user.py
|   |-- manage_memory.py
|   |-- reset_session.py
|   |-- show_memory.py
|   `-- summarise_old_messages.py
|-- .env
|-- main.py
|-- requirements.txt
`-- README.md
```

## Memory Management

Each user is stored in memory as:

```python
{
    "summary": "",
    "history": []
}
```

- `summary` contains important facts carried over from older conversations.
- `history` contains recent user and assistant messages.
- `MAX_RECENT_MESSAGE`: number of recent messages retained.
- `SUMMARY_TRIGGER`: history length that triggers summarization.

The summarizer preserves useful facts, preferences, names, IDs, locations, constraints, and unresolved issues while removing small talk and avoiding invented information.

> Memory is stored only in the running Python process. Restarting the application clears all users and conversations.

## Prerequisites
- Python 3.10 or later
- An OpenAI API key
- Internet access

## Memory Configuration

Configure memory behavior in `config/config.yaml`:

```yaml
threshold:
  MAX_RECENT_MESSAGE: 4
  SUMMARY_TRIGGER: 6
```

- `MAX_RECENT_MESSAGE` retains the latest 4 messages after summarization.
- `SUMMARY_TRIGGER` starts summarization once history reaches 6 messages.

## Run the Application

From the project root, run:

```bash
python main.py
```

Example session:

```text
Enter your user_id : user-123
Enter your query (type 'exit' to quit): Hello
CURRENT USER INPUT: Hello
CURRENT AI RESPONSE: Hello! How can I help you?
```

## Module Overview

| Module | Responsibility |
| --- | --- |
| `main.py` | Loads configuration and environment variables, creates the OpenAI client, and runs the chat loop |
| `src/chat_processor.py` | Coordinates the complete chat request and memory update process |
| `src/get_user.py` | Creates and returns user-specific memory state |
| `src/build_context.py` | Builds the system, summary, and recent-history context sent to the model |
| `src/get_llm_response.py` | Calls the OpenAI Chat Completions API |
| `src/manage_memory.py` | Triggers summarization and retains recent messages |
| `src/summarise_old_messages.py` | Updates the existing summary from older conversation messages |
| `src/show_memory.py` | Displays the user's summary and recent history |
| `src/reset_session.py` | Clears the memory for an existing user |
| `src/config_loader.py` | Loads YAML application configuration |

## Limitations
- Memory is not persistent across application restarts.
- There is no database or external memory store.

