import logging
from typing import Any, Dict

from google.adk.sessions import InMemorySessionService, Session

# ------------------------- EXCEPTIONS
class SessionServiceError(Exception):
    """Base exception for errors raised by the SessionService."""
    pass


class SessionCreationError(SessionServiceError):
    """Raised when creating a session fails."""
    pass


class SessionNotFoundError(SessionServiceError):
    """Raised when a requested session cannot be found."""
    pass



# ------------------------- MAIN CLASS
class SessionService:
    """
    A wrapper around a session management service (e.g., InMemorySessionService)
    to abstract the underlying implementation.

    This allows for easily swapping the session storage mechanism (e.g., to a
    database or a cloud-based service) in the future without changing the
    business logic that uses this service.
    """
    def __init__(self):
        """Initializes the SessionService."""
        self._inner = InMemorySessionService() #Don't use this type of session in production !!!!
        self.logger = logging.getLogger(__name__)


    

    async def create_session(
        self, *, app_name: str, user_id: str, session_id: str | None = None, state: Dict[str, Any] | None = None
    ) -> Session:
        """
        Creates a new session.

        async def get_session(self, *, app_name: str, user_id: str, session_id: str):
            # Recupera la sessione esistente
            return await self._inner.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
            If `session_id` is not provided, the underlying service may autogenerate one.

            Args:
                app_name: The name of the application.
                user_id: The ID of the user associated with the session.
                session_id: (Optional) The specific ID for the new session.
                state: (Optional) The initial state of the session.

            Returns:
                The newly created Session object.

            Raises:
                SessionCreationError: If the session could not be created.
        """
        
        self.logger.info(f"Attempting to create session for user '{user_id}' with session_id '{session_id}'.")
        try:
            session = await self._inner.create_session(app_name=app_name, user_id=user_id, session_id=session_id, state=state)
            self.logger.info(f"Successfully created session '{session.id}' for user '{user_id}'.")
            return session
        except Exception as e:
            self.logger.error(f"Failed to create session for user '{user_id}': {e}", exc_info=True)
            raise SessionCreationError(f"Could not create session for user '{user_id}'.") from e



    async def get_session(self, *, app_name: str, user_id: str, session_id: str) -> Session:
        """
        Retrieves an existing session by its ID.

        Args:
            app_name: The name of the application.
            user_id: The ID of the user associated with the session.
            session_id: The ID of the session to retrieve.

        Returns:
            The retrieved Session object.

        Raises:
            SessionNotFoundError: If the session with the given ID does not exist.
        """
        self.logger.debug(f"Attempting to retrieve session '{session_id}' for user '{user_id}'.")
        try:
            return await self._inner.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
        except Exception as e:
            self.logger.warning(f"Failed to retrieve session '{session_id}' for user '{user_id}': {e}", exc_info=True)
            raise SessionNotFoundError(f"Session '{session_id}' not found.") from e

    @property
    def inner(self):
        # per accesso diretto se serve
        """Provides direct access to the wrapped service instance, if needed."""
        return self._inner