from google.adk.agents.callback_context import CallbackContext
from google.genai import types

from agent_service.models.user_model_example import UserProfileDict #to see number of token




def check_user_tokens(callback_ctx: CallbackContext) -> types.Content | None:
    """
    Checks if the user has enough tokens to make a request.

    This function is designed to be used as a `before_agent_callback`. It checks
    the user's token count, which is expected to be stored in the session
    state. If the user has zero or fewer tokens, it interrupts the agent's
    execution by returning a `types.Content` object with an error message.

    Args:
        callback_ctx: The context object provided by the ADK, containing
            session information and state.

    Returns:
        A `types.Content` object with an error message if the user has no
        tokens, otherwise `None` to allow the agent to proceed.
    """
    # TODO: Implement the actual authentication logic.
    # For now, we allow the agent to proceed by returning None.
    return None