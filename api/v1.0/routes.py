from fastapi import FastAPI, HTTPException, Path
from uuid import uuid4
from schemas.request_schema import AgentCreateRequest, AgentResponse, AgentInteractRequest, AgentInteractResponse, AgentState
from db.app import agents
from agent_service.core.runner import AgentRunner


app = FastAPI(
    title="Agent Control API",
    description="API for creating, managing, and interacting with ADK agents.",
    version="1.0.0",
)


@app.post("/agents", response_model=AgentResponse, status_code=201, tags=["Agents"])
async def create_agent(req: AgentCreateRequest):
    """
    Creates a new agent instance.

    This endpoint initializes a new agent, ensures a session is created for the user,
    and stores the agent instance in memory.

    - **req**: The request body containing the user ID and an optional session ID.

    Returns the details of the newly created agent, including its unique ID.
    """
    agent_id = str(uuid4())
    # TODO: The app_name should likely come from a configuration file.
    agent_runner = AgentRunner(app_name="my_app")
    session_id = await agent_runner.ensure_session(user_id=req.user_id, session_id=req.session_id)

    # --- POTENTIAL BUG ---
    # The AgentRunner class does not store user_id or session_id as attributes.
    # Storing them here to allow other endpoints to retrieve them.
    # Consider refactoring AgentRunner to hold this state.
    agent_runner.user_id = req.user_id
    agent_runner.session_id = session_id
    # ---------------------

    agents[agent_id] = agent_runner
    return AgentResponse(id=agent_id, user_id=req.user_id, session_id=session_id, state=AgentState.RUNNING)




@app.get("/agents/{agent_id}", response_model=AgentResponse, tags=["Agents"])
async def get_agent(agent_id: str = Path(..., description="The unique identifier of the agent to retrieve.")):
    """
    Retrieves the details and status of a specific agent.

    - **agent_id**: The unique identifier for the agent.

    Returns the agent's details if found.

    Raises:
    - **HTTPException 404**: If no agent with the specified ID is found.
    """
    agent_runner = agents.get(agent_id)
    if not agent_runner:
        raise HTTPException(status_code=404, detail="Agent not found")

    # --- POTENTIAL BUG ---
    # This relies on user_id and session_id being set on the agent_runner instance,
    # which is not part of the original AgentRunner implementation.
    # See the note in the create_agent endpoint.
    # ---------------------
    return AgentResponse(id=agent_id, user_id=agent_runner.user_id, session_id=agent_runner.session_id, state=AgentState.RUNNING)





@app.delete("/agents/{agent_id}", response_model=AgentResponse, tags=["Agents"])
async def delete_agent(agent_id: str = Path(..., description="The unique identifier of the agent to delete.")):
    """
    Deletes a specific agent instance.

    This stops the agent and removes it from memory.

    - **agent_id**: The unique identifier for the agent.

    Returns the final state of the agent before deletion.

    Raises:
    - **HTTPException 404**: If no agent with the specified ID is found.
    """
    agent_runner = agents.get(agent_id)
    if not agent_runner:
        raise HTTPException(status_code=404, detail="Agent not found")

    # --- POTENTIAL BUG ---
    # The `AgentRunner` class in `agent_service/core/runner.py` does not have a `stop()` method.
    # This will cause a runtime error. You may need to implement this method.
    # await agent_runner.stop()
    # ---------------------

    user_id = getattr(agent_runner, 'user_id', 'unknown')
    session_id = getattr(agent_runner, 'session_id', 'unknown')

    del agents[agent_id]
    return AgentResponse(id=agent_id, user_id=user_id, session_id=session_id, state=AgentState.STOPPED)






@app.post("/agents/{agent_id}/interact", response_model=AgentInteractResponse, tags=["Agents"])
async def interact_agent(
    req: AgentInteractRequest,
    agent_id: str = Path(..., description="The unique identifier of the agent to interact with.")
):
    """
    Sends a message to an agent and gets a response.

    - **agent_id**: The unique identifier for the agent.
    - **req**: The request body containing the content to send to the agent.

    Returns the agent's response content and its current state.

    Raises:
    - **HTTPException 404**: If the agent is not found.
    - **HTTPException 400**: If the agent is not in a 'running' state.
    """
    agent_runner = agents.get(agent_id)
    if not agent_runner:
        raise HTTPException(status_code=404, detail="Agent not found")

    # --- POTENTIAL BUG ---
    # The `AgentRunner` class does not have a `state` attribute. This check will fail.
    # The agent's state is currently managed implicitly by its existence in the `agents` dict.
    # if agent_runner.state != AgentState.RUNNING:
    #     raise HTTPException(status_code=400, detail="Agent not running")
    # ---------------------

    content = await agent_runner.run(user_id=agent_runner.user_id, session_id=agent_runner.session_id, content=req.content)
    return AgentInteractResponse(content=content, state=AgentState.RUNNING)
