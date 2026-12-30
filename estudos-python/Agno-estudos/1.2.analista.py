from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
import os

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    name="Analista Financeiro",
    description="Um agente especializado em análises financeiras e cotações de ações.",
    model=OpenAIChat(id="gpt-5-mini", api_key=os.getenv("OPENAI_API_KEY"), reasoning_effort="low"),
    tools=[YFinanceTools()],
    db=SqliteDb(db_file="agent_data.db"),
    add_history_to_context=True,
    num_history_runs=3
)

agent.print_response("Qual a cotação atual da petrobras?")
agent.print_response("Qual a cotação atual da vale?")
agent.print_response("Quais cotações ja consultamos?")
