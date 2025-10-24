# agent_service/runner.py

import logging

from google.adk.runners import Runner
from google.adk.events import Event
from google.genai import types
from google.adk.sessions import Session

from agents.root_agent.agent import create_agent 
from .session_service import SessionService


class AgentRunnerError(Exception):
    """Base class for exceptions raised by AgentRunner."""
    pass


class AgentRunner:
    """
    Manages agent execution + session creation and retrieval.

    This class acts as the main orchestrator, connecting the session service
    with the ADK agent runner. It provides methods to manage the session
    lifecycle and to execute the agent with user messages.

    Attributes:
        app_name (str): The application name, used for session namespacing.
        session_svc (SessionService): The wrapper service for session management.
        agent: The main agent instance to be executed.
        runner (Runner): The ADK runner instance that executes the agent.
    """
    def __init__(self, app_name: str):
        """
        Initializes the AgentRunner.

        Args:
            app_name: The name of the application.
        """
        self.app_name = app_name
        self.session_svc = SessionService()
        self.agent = create_agent()
        self.runner = Runner(agent=self.agent, app_name=self.app_name, session_service=self.session_svc.inner)



    # ------------------ Session Management
    async def ensure_session(self, *, user_id: str, session_id: str | None = None) -> str:
        """
        Ensures a session ID exists, creating a new session if one is not provided or found.

        If `session_id` is None, it creates a new session for the user and returns
        the newly created session ID.
        If `session_id` is provided, it first tries to retrieve the session. If not found,
        it creates a new session with the given `session_id`.

        Args:
            user_id: The ID of the user associated with the session.
            session_id: (Optional) The ID of an existing session.

        Returns:
            The ID of the existing or newly created session.

        Raises:
            AgentRunnerError: If creating a new session fails.
        """
        try:
            # Case 1: session_id is None
            if session_id is None:
                logging.info(f"No session_id provided for user '{user_id}'. Creating a new session.")
                session = await self.session_svc.create_session(app_name=self.app_name, user_id=user_id)
            else:
                try:
                    # Try to get the session first
                    session = await self.session_svc.get_session(app_name=self.app_name, user_id=user_id, session_id=session_id)
                except Exception: # Assuming get_session fails if not found
                    logging.info(f"Session '{session_id}' not found. Creating a new one with this id.")
                    session = await self.session_svc.create_session(app_name=self.app_name, user_id=user_id, session_id=session_id)
            return session.id
        except Exception as e:
            logging.error(f"Failed to ensure session for user '{user_id}': {e}", exc_info=True)
            raise AgentRunnerError(f"Could not create or retrieve session for user '{user_id}'.") from e


    # ------------------ Session Retrieval
    async def get_session(self, *, user_id: str, session_id: str) -> Session:
        """
        Retrieves an existing session using the session service.

        Args:
            user_id: The ID of the user associated with the session.
            session_id: The ID of the session to retrieve.

        Returns:
            The retrieved Session object.

        Raises:
            AgentRunnerError: If the session cannot be retrieved.
        """
        try:
            logging.debug(f"Retrieving session '{session_id}' for user '{user_id}'.")
            session= await self.session_svc.get_session(app_name=self.app_name, user_id=user_id, session_id=session_id)
            return session
        except Exception as e: # Catches any error from the session service
            logging.error(f"Failed to retrieve session '{session_id}': {e}", exc_info=True)
            raise AgentRunnerError(f"Could not retrieve session '{session_id}'.") from e


    # ----------------------- Agent Execution
    async def run(self, user_id: str, session_id: str, content: types.Content) -> types.Content | None:
        """
        Invokes the agent with a message and returns the final response content.

        Args:
            user_id: The user's ID.
            session_id: The session's ID.
            content: The message content to send to the agent (e.g., text, images).

        Returns:
            The content (types.Content) of the agent's final response, or None if
            the agent does not produce a final response with content.

        Raises:
            AgentRunnerError: If an error occurs during agent execution.
        """
        try:
            logging.info(f"Executing runner for session '{session_id}'.")
            events = self.runner.run_async(user_id=user_id, session_id=session_id, new_message=content)

            async for ev in events:
                if ev.is_final_response():
                    logging.info(f"Received final response for session '{session_id}'.")
                    return ev.content  # Può essere Content o None

            logging.warning(f"Runner finished without a final response for session '{session_id}'.")
            return None
        except Exception as e:
            logging.error(f"Error during runner execution for session '{session_id}': {e}", exc_info=True)
            # Encapsulate the original exception to preserve context
            raise AgentRunnerError(f"Agent execution failed: {e}") from e