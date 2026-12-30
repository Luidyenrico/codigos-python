from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.reader.pdf_reader import PDFReader

from fastapi import FastAPI
import uvicorn
import asyncio


import os
from dotenv import load_dotenv
load_dotenv()

vector_db = ChromaDb( collection="pdf_agent", path="tmp/chromadb", persistent_client=True )

knowledge = Knowledge(vector_db=vector_db)

db = SqliteDb( session_table="agent_session", db_file="tmp/agent.db")

agent = Agent(
    name="Agente de PDF",
    model=OpenAIChat(id="gpt-5-nano", api_key=os.getenv("OPENAI_API_KEY")),
    db=db,
    knowledge=knowledge,
    instructions="Você deve chamar o usuário de senhor",
    description="",
    search_knowledge=True,
    debug_mode=True
)


#FASTAPI --------------

app = FastAPI(title="Agente de PDF com FastAPI", description="Um agente que responde perguntas sobre PDFs usando FastAPI", version="1.0.0")

@app.post("/agente_pdf")
def agente_pdf(pergunta: str):
    response = agent.run(pergunta)
    message = response.messages[-1]
    return {"message": message.content}

if __name__ == "__main__":
    asyncio.run(knowledge.add_content_async(
        url="https://s3.sa-east-1.amazonaws.com/static.grendene.aatb.com.br/releases/2446_PR_3T25.pdf",
        metadata={"source": "Relatório Trimestral Grendene 3T25", "type": "pdf"},
        skip_if_exists=True,
        reader=PDFReader()
    )
)
    uvicorn.run("fastapiaula:app", host="0.0.0.0", port=8000, reload=True)