from typing import Dict, Any
from agent_service.models.user_model_example import UserProfileDict
from google.adk.tools import AgentTool
from google.adk.models import lite_llm


# ----------------------------------- Before call the runner
def verify_credentials(user_data: Dict[str, Any]) -> bool:
    """
    Verifies if the provided user data contains valid credentials.

    This function is a placeholder for a real authentication mechanism. It should
    be replaced with logic to validate credentials, for example by decoding a
    JWT, checking a session token, or querying a user database.

    Args:
        user_data: A dictionary containing user information, such as an
            authentication token or credentials.

    Returns:
        True if the credentials are valid, False otherwise.
    """
    # TODO: Implement actual credential verification logic.
    # For example, decode a JWT or look up a token in a database.
    return True




# ------------------------------------------ Utils for Paid users
def external_check_subscription(user_id: str) -> bool:
    """
    Checks if a user has an active subscription via an external service.

    This is a placeholder function. In a real-world application, this would
    make an API call to a billing or subscription management service (e.g., Stripe)
    to determine the user's subscription status.

    Args:
        user_id: The unique identifier for the user.

    Returns:
        True if the user has an active subscription, False otherwise.
    """
    # TODO: Implement the logic to call an external subscription service.
    return True
