# AI Personal Assistant

A local LLM-powered AI Personal Assistant built with LangChain, Ollama, FastAPI, SQLite, and Docker.

## 1. Project Overview

This project is an AI Personal Assistant that can:

- Communicate with a local LLM (no cloud LLM API needed).
- Remember conversation history, even after a restart.
- Perform calculations using custom tools.
- Search the web using Tavily.
- Manage multiple chat sessions.
- Provide a REST API using FastAPI.
- Run inside a Docker container.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | Agent framework |
| Ollama | Local LLM runtime |
| Llama 3.2 3B | Language model |
| FastAPI | REST API backend |
| SQLite | Persistent conversation memory |
| LangGraph Checkpointer | Conversation state persistence |
| Tavily | Web search |
| Docker | Application containerization |
| Docker Compose | Container management |

## 3. Project Structure

```
ai-personal-assistant/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── .env
├── data/
│   └── checkpoints.sqlite
├── src/
│   ├── llm/
│   │   ├── client.py
│   │   └── prompts.py
│   ├── agents/
│   │   └── assistant_agent.py
│   ├── tools/
│   │   ├── calculator.py
│   │   └── search.py
│   ├── memory/
│   │   └── checkpointer.py
│   ├── api/
│   │   ├── schemas.py
│   │   └── routes.py
│   └── main.py
└── tests/
    ├── test_api.py
    └── test_agent_memory.py
```

## 4. Requirements

- Ubuntu or another supported operating system
- Python 3.12+ (only for running without Docker)
- Docker and Docker Compose
- [Ollama](https://ollama.com) with the `llama3.2:3b` model
- A Tavily API key

## 5. Configuration

Create a `.env` file in the project root:

```
TAVILY_API_KEY=your_tavily_api_key
```

Never commit `.env` or any other secret to Git. Make sure `.gitignore` contains `.env` and `data/`.

When running with Docker, `docker-compose.yml` sets `OLLAMA_BASE_URL` for you.
When running locally, the app uses `http://localhost:11434` by default.

## 6. Run with Docker (Recommended)

In this setup, Ollama runs on the **host machine** and the API runs in a container.

**Step 1: Install the model on the host**

```
ollama pull llama3.2:3b
```

**Step 2: Make sure the container can reach Ollama**

- Windows / macOS (Docker Desktop): works with the default Ollama settings.
- Linux: Ollama must listen on all interfaces, not only `127.0.0.1`.
  Set `OLLAMA_HOST=0.0.0.0` for the Ollama service and restart it.
  Use a firewall so that Ollama is not exposed to the public network.

**Step 3: Create the data folder before the first start**

```
mkdir -p data
```

This folder is mounted into the container. If Docker creates it, it may be owned by root and the app will not be able to write the SQLite database.

**Step 4: Build and start**

```
docker compose up -d --build
```

**Useful commands**

```
docker compose ps                  # container status
docker compose logs -f assistant   # live logs
docker compose down                # stop and remove containers
```

## 7. Run Locally (without Docker)

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
python -m src.main
```

The server starts at `http://127.0.0.1:8000`. Run it from the project root so that the `src` imports work.

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/chat` | Chat with the AI Assistant |

**Chat request**

```json
{
  "session_id": "user_001",
  "message": "Hello, AI!"
}
```

**Chat response**

```json
{
  "session_id": "user_001",
  "response": "Hello! How can I help you?"
}
```

Validation rules: `session_id` must be 1 to 100 characters, `message` must be 1 to 5000 characters. Invalid input returns HTTP 422.

## 9. API Documentation

After starting the application, open:

- Swagger UI: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## 10. Conversation Memory

The application stores conversations in SQLite using a LangGraph checkpointer.
Each conversation is identified by a `session_id`.

- Same session ID: continues the same conversation.
- Different session ID: starts a separate conversation.

The database file is `data/checkpoints.sqlite`. With Docker it lives in the host's `data/` folder through a bind mount, so history survives container restarts and rebuilds.

## 11. Architecture

```
User
  |
  v
FastAPI
  |
  v
LangChain Agent
  |
  +------> Ollama / Llama 3.2 3B
  |
  +------> Calculator Tool
  |
  +------> Tavily Search Tool
  |
  +------> SQLite Checkpointer
  |
  v
Response
```

## 12. Testing

Install the test dependencies and run the automated tests from the project root:

```
pip install -r requirements-dev.txt
python -m pytest
```

`tests/test_agent_memory.py` is an interactive script, not an automated test. It needs Ollama running. Run it separately:

```
python -m tests.test_agent_memory
```

If pytest tries to collect it and hangs, rename it (for example `manual_memory_check.py`) or put the input loop inside `if __name__ == "__main__":`.

## 13. Troubleshooting

| Problem | Things to check |
|---|---|
| `/health` works but `/chat` returns 500 | Ollama is not reachable. Check that Ollama is running, the model is pulled, and `OLLAMA_BASE_URL` is correct. Read `docker compose logs assistant`. |
| `connection refused` to Ollama on Linux | Ollama is only listening on `127.0.0.1`. Set `OLLAMA_HOST=0.0.0.0`. |
| `unable to open database file` | The `data/` folder is missing or not writable. Create it before `docker compose up`. |
| Error about the Tavily API key at startup | Check that `.env` exists and contains `TAVILY_API_KEY`. |
| `ModuleNotFoundError: No module named 'src'` | Run commands from the project root, and use `python -m ...`. |

## 14. Future Improvements

- Authentication and authorization (the API currently has none, so do not expose it publicly)
- Limit or trim long conversation history
- RAG document research
- Advanced multi-agent workflows
- Agent evaluation and monitoring
- Production deployment
- CI/CD pipeline

## 15. Project Status

Core application and Docker deployment configuration have been developed.

Final verification of agent tool calling, conversation memory persistence after a restart, and automated tests should be completed before marking the project production-ready.

---

Built with Python, LangChain, Ollama, FastAPI, and Docker.
