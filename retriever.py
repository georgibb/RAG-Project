import os
import chromadb
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("GEMINI_API_KEY is not set.")
    raise SystemExit

client = genai.Client(api_key=api_key)

def create_query_embedding(query_text):
    try:
        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=query_text,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=768,
            ),
        )
    except Exception as e:
        raise RuntimeError(f"Failed to create query embedding: {e}")
    return response.embeddings[0].values

def search_database(query_text, n_results=3):
    query_vector = create_query_embedding(query_text)

    chroma_client = chromadb.PersistentClient(path="./chroma_db")
    try:
        collection = chroma_client.get_collection(name="my_notes")
    except Exception:
        raise RuntimeError("No database found — please run vector_store.py first")

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=n_results
    )
    return results