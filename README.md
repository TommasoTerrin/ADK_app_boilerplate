# ADK Agent Control Service Boilerplate

> **:warning: WORK IN PROGRESS :warning:**
> This project is currently under active development and is **not yet fully functional**. It contains known bugs and requires further testing and implementation. Please use it as a structural reference or a starting point for development, not as a production-ready solution.

## Overview

This project is a boilerplate for building a backend service to manage and interact with conversational agents created using the **Google Agent Development Kit (ADK)**. It provides a scalable and containerized foundation using **FastAPI** for the API layer and a clear separation of concerns for agent logic, session management, and data persistence.

The primary goal is to offer a clean, robust starting point for developing complex, stateful conversational applications powered by Google's generative models.

## Key Features

- **RESTful API**: A FastAPI-based API for managing the agent lifecycle (create, retrieve, delete, interact).
- **ADK Integration**: Core logic built around the `google-adk` library for running agents.
- **Session Management**: A wrapped service for handling user sessions, currently using an in-memory store.
- **Scalable Architecture**: A clear separation between the API layer (`api/`), core agent services (`agent_service/`), and data (`db/`).
- **Containerized**: Comes with a multi-stage `Dockerfile` for building optimized and secure production images.
- **Configuration-Driven**: Manages settings like API keys and model names via environment variables (`.env` file).
- **Auto-Generated Documentation**: Leverages FastAPI to provide interactive API documentation (via Swagger UI and ReDoc).

## Project Structure

```
├── api/
│   ├── schemas/      # Pydantic models for API request/response validation
│   └── v1.0/         # API version 1.0 routes
├── agent_service/
│   ├── agents/       # Core agent definitions and logic
│   ├── core/         # Main application logic (runner, session service, config)
│   └── models/       # Business logic data models
├── db/
│   └── app.py        # Mock in-memory database for storing agent instances
├── .env.example      # Template for environment variables
├── Dockerfile        # For building the application container
└── requirements.txt  # Python dependencies
```

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

- Python 3.11+
- Docker (for containerized deployment)
- A virtual environment tool like `venv`

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/ADK_app_boilerplate.git
    cd ADK_app_boilerplate
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # On Windows
    python -m venv .venv
    .venv\Scripts\activate
    
    # On macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt 
    ```

4.  **Set up environment variables:**
    Copy the example file to `.env` and fill in your details, especially your Google API key.
    ```bash
    cp .env.example .env
    ```
    Now, edit the `.env` file:
    ```ini
    # .env file
    APP_NAME="my-adk-app"
    MODEL_NAME="gemini-1.5-flash"
    MODEL_API_KEY="YOUR_GOOGLE_API_KEY_HERE"
    ```

### Running the Application

#### Locally for Development
Use `uvicorn` to run the FastAPI server. The `--reload` flag will automatically restart the server on code changes.
```bash
uvicorn api.v1_0.routes:app --host 0.0.0.0 --port 8000 --reload
```
Once running, you can access the interactive API documentation at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

#### Using Docker
Build and run the application in a container.
```bash
# 1. Build the Docker image
docker build -t adk-agent-service .

# 2. Run the container
docker run -p 8000:8000 --env-file .env adk-agent-service
```
The service will be available at `http://localhost:8000`.

## Known Issues & TODOs

As mentioned, this is a work in progress. Here are some of the known areas that need to be addressed:

- **Bug**: The `AgentRunner` class does not persist `user_id` and `session_id`, leading to `AttributeError` in `get`, `delete`, and `interact` endpoints. This state needs to be properly managed within the agent instance.
- **Bug**: The `delete_agent` endpoint calls a non-existent `agent_runner.stop()` method. This needs to be implemented or removed.
- **Bug**: The state check in the `interact_agent` endpoint (`agent_runner.state`) will fail as the `AgentRunner` class has no `state` attribute.
- **TODO**: The `content` field in `AgentInteractRequest` and `AgentInteractResponse` is typed as `Any`. It should be replaced with a Pydantic model that accurately represents the `google.genai.types.Content` structure.
- **TODO**: The current session service (`InMemorySessionService`) is not suitable for production. It should be replaced with a persistent store (e.g., Redis, a SQL database).
- **TODO**: The root agent in `agent_service/agents/root_agent/agent.py` is a placeholder and needs to be implemented with actual tools and logic.
