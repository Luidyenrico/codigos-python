from agno.os import AgentOS
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.reader.pdf_reader import PDFReader

import os
from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())



vector_db = ChromaDb( collection="pdf_agent_final", path="tmp/chromadb", persistent_client=True )
knowledge = Knowledge(vector_db=vector_db)

db = SqliteDb( session_table="agent_session_ultimo", db_file="tmp/agent_final.db")

agent = Agent(
    id= "agente_de_pdf",
    name="Agente de PDF",
    model=OpenAIChat(id="gpt-5-nano", api_key=os.getenv("OPENAI_API_KEY")),
    db=db,
    knowledge=knowledge,
    instructions="Você deve chamar o usuário de senhor",
    description="",
    enable_user_memories=True,
    search_knowledge=True,
    num_history_runs=3,
    debug_mode=True
)

agent_os = AgentOS(
    name="Agente de PDF final",
    agents=[agent],
    )


app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="testeagentos:app", host="0.0.0.0", reload=True)