from pydantic import BaseModel, Field
from enum import Enum
from typing import Any # Usato per rappresentare 'google.genai.types.Content'


class AgentState(str, Enum):
    """
    Enumeration of possible states for an agent.
    """
    INIT = "init"  # The agent has been initialized but is not yet running.
    RUNNING = "running"  # The agent is currently running and ready to interact.
    STOPPED = "stopped"  # The agent has been stopped and can no longer interact.
    ERROR = "error"  # The agent has encountered an error.







# ---------------------------------------------------------------------------------------------------------------

class AgentCreateRequest(BaseModel):
    """
    Request model for creating a new agent.
    """
    user_id: str = Field(
        ...,
        description="The unique ID of the user who owns the agent.",
        example="user-123"
    )
    session_id: str | None = Field(
        None,
        description="(Optional) The ID of an existing session to associate. If not provided, a new one will be created.",
        example="session-abc-456"
    )






class AgentResponse(BaseModel):
    """
    Response model representing the status and details of an agent.
    """
    id: str = Field(
        ...,
        description="The unique ID generated for the agent.",
        example="a1b2c3d4-e5f6-7890-1234-567890abcdef"
    )
    user_id: str = Field(
        ...,
        description="The ID of the user associated with the agent.",
        example="user-123"
    )
    session_id: str = Field(
        ...,
        description="The ID of the conversation session associated with the agent.",
        example="session-abc-456"
    )
    state: AgentState = Field(
        ...,
        description="The current state of the agent.",
        example=AgentState.RUNNING
    )






class AgentInteractRequest(BaseModel):
    """
    Request model for sending input to an agent.
    """
    # TODO: Sostituire 'Any' con un modello Pydantic che rispecchi 'google.genai.types.Content'
    # TODO: Replace 'Any' with a Pydantic model that mirrors 'google.genai.types.Content'
    content: Any = Field(
        ...,
        description="The content to send to the agent (e.g., text, images).",
        example={"parts": [{"text": "Hello, how are you?"}]}
    )






class AgentInteractResponse(BaseModel):
    """
    Response model after an interaction with the agent.
    """
    # TODO: Sostituire 'Any' con un modello Pydantic che rispecchi 'google.genai.types.Content'
    # TODO: Replace 'Any' with a Pydantic model that mirrors 'google.genai.types.Content'
    content: Any | None = Field(
        None,
        description="The content of the agent's final response.",
        example={"parts": [{"text": "I'm doing well, thank you! How can I help you?"}]}
    )
    state: AgentState = Field(
        ...,
        description="The state of the agent after the interaction.",
        example=AgentState.RUNNING
    )

