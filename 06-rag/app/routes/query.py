from fastapi import APIRouter, HTTPException
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(
    prefix="/query",
    tags=["query"]
)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

# Embedding model for query
embedding_model = OpenAIEmbeddings(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
    model="qwen/qwen3-embedding-8b",
    check_embedding_ctx_length=False
)

# Vector DB
def get_vector_db():
    try:
        vector_db = QdrantVectorStore.from_existing_collection(
        collection_name="sample_collection",
        embedding=embedding_model,
        url="http://localhost:6333"
        )
    except Exception:
        raise HTTPException(status_code=403, detail="No documents indexed yet, or Qdrant isn't running.")
    return vector_db

@router.post("/")
def query(question: str):
    """This function handles the query endpoint. It takes a question as input and returns a response."""
    vector_db = get_vector_db()
    search_results = vector_db.similarity_search(query=question)

    context = "".join(
        [
            f"[Page {result.metadata.get('page', 'unknown')}] {result.page_content}" for result in search_results
        ]
    )
    
    SYSTEM_PROMPT = f"""
    You are a helpful assistant that answers questions based on the provided context.
    If the context does not contain the answer respond with "I don't know."

    Also include page number of the context in your answer if applicable.
    Context:
    {context}
    """

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ]
    )
    return {"question": question, "answer": response.choices[0].message.content}