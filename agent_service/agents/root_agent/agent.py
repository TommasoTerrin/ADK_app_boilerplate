
from google.adk.models.lite_llm import  LiteLlm #LiteLLMClient??
from google.adk.agents import LlmAgent #Or choose wich one u prefer
from google.adk.tools import ToolContext, FunctionTool

from core.config import MODEL_API_KEY, MODEL_NAME

from dotenv import load_dotenv
load_dotenv()




"""
NOTA: qui devi rivedere la questione del modello "generico"
"""

def create_agent():
    model= LiteLlm(model=MODEL_NAME)
    
    root_agent = LlmAgent(
        name= 'root_agent_with_auth',
        model=model,
        sub_agents= [],
        instruction="""
            Questo agente prima di fare la sua logica controlla che l’utente sia autenticato: nome, email, token validi.
            Se non lo è, avvia il flusso di conferma / inserimento dati.
        """,
        before_agent_callback= [], 
        tools= [],
        #add all u need
    )

    return root_agent



