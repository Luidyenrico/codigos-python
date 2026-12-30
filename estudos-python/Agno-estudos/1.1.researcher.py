from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools
from agno.agent import Agent

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model = Groq(id="llama-3.3-70b-versatile"),
    tools=[TavilyTools()]
)

agent.print_response("Use suas ferramentas para me dizer a previsão do tempo no Distrito Federal para os próximos 3 dias.")
