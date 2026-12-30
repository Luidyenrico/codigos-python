from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.chunking.semantic import SemanticChunking
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.vectordb.chroma import ChromaDb

import os
from dotenv import load_dotenv
load_dotenv()

db = SqliteDb("test_rag.db")

# -- RAG 
vector_db = ChromaDb(  
    collection="test_rag_collection",
    path="chroma_data",
    embedder=OpenAIEmbedder(id="text-embedding-3-small", api_key=os.getenv("OPENAI_API_KEY")),
    persistent_client=True)

knowledge = Knowledge(
    vector_db=vector_db
)

knowledge.add_content(
    path="Guia de Estudos IA.pdf",
    reader=PDFReader(
        chunking_strategy=SemanticChunking()
    ),
    skip_if_exists=True
)

agent = Agent(
    name="RAG Agent",
    description="Um agente que utiliza RAG para responder perguntas com base em uma base de conhecimento.",
    model=OpenAIChat(id="gpt-5-nano", api_key=os.getenv("OPENAI_API_KEY")),
    db=db,
    instructions= "Responda apenas com base na base de conhecimento. Se a informação não existir, diga explicitamente que não foi encontrada.",
    enable_user_memories=True,
    add_memories_to_context=True,
    knowledge=knowledge,
    add_history_to_context=True,
    num_history_runs=3
)


agent.print_response("Ola, voce conseguiria me dizer um pouco mais sobre esse documento?", session_id="sessao_2", user_id="analista_pdfs")

