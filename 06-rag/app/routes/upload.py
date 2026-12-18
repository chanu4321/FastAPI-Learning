from pathlib import Path
from dotenv import load_dotenv
import os
import shutil
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from fastapi import APIRouter, UploadFile

load_dotenv()  # Load environment variables from .env file

router = APIRouter(prefix="/upload", tags=["upload"])

upload_dir = Path("data")
upload_dir.mkdir(parents=True, exist_ok=True)

@router.post("/")
def upload(pdf: UploadFile):
    safe_name = f"{Path(pdf.filename).name}"
    pdf_path = Path(upload_dir / safe_name)

    try:
        with pdf_path.open("wb") as buffer:
            shutil.copyfileobj(pdf.file, buffer)

        # PDF Loader
        loader = PyPDFLoader(str(pdf_path))
        docs = loader.load()

        # Split the documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size = 1000,
            chunk_overlap=400
        )

        chunks = text_splitter.split_documents(documents=docs)

        # Embedding the chunks using OpenAI embeddings
        embedding_model = OpenAIEmbeddings(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
        model="qwen/qwen3-embedding-8b",
        check_embedding_ctx_length=False
    )

        # Create a Qdrant Vector Store
        vector_store = QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name="sample_collection_2",
        url="http://localhost:6333"
    )
    finally:
        pdf.file.close()
    
    return ("Vector store created and documents indexed successfully.")