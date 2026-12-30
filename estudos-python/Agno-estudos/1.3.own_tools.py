from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.openai import OpenAIChat

from dotenv import load_dotenv
load_dotenv()

def celsius_to_fh(temperatura_celsius: float):
    """
    Converte Celsius para Fahrenheit
    Args:
        temperatura_celsius (float): Temperatura em graus Celsius
    Returns:    
        float: Temperatura em graus Fahrenheit
    """
    return (temperatura_celsius * 9/5) + 32

agent = Agent(
    model = OpenAIChat(id="gpt-4.1-mini"),
    tools=[TavilyTools(),
           celsius_to_fh,
           ],
)

agent.print_response("Use suas ferramentas para me dizer a previsão do tempo no Distrito Federal para os próximos 3 dias.")


