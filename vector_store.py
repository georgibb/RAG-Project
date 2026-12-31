import os
import chromadb
from google import genai
from google.genai import types
from chunker import read_notes, chunk_text
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("GEMINI_API_KEY is not set.")
    raise SystemExit

client = genai.Client(api_key=api_key)
print("Gemini client is ready.")

def create_document_embeddings(texts):
    print(f"Gemini is processing {len(texts)} chunks...")
    try:
        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=texts,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                output_dimensionality=768,
            ),
        )
    except Exception as e:
        print(f"Embedding failed: {e}")
        raise
    return [embedding.values for embedding in response.embeddings]

def main():
    source_file = "data/notes.txt"
    raw_text = read_notes(source_file)

    if not raw_text:
        print("No text found.")
        return

    chunks = chunk_text(raw_text, chunk_size=500, overlap=50)
    print(f"Retrieved {len(chunks)} chunks.")

    vectors = create_document_embeddings(chunks)
    print("Embeddings are ready.")

    chroma_client = chromadb.PersistentClient(path="./chroma_db")

    try:
        chroma_client.delete_collection("my_notes")
        print("The old collection was deleted.")
    except Exception:
        pass

    collection = chroma_client.create_collection(name="my_notes")

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    metadatas = [
        {"source": source_file, "chunk_index": i}
        for i in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=vectors,
        metadatas=metadatas,
    )

    print(f"Added {len(chunks)} chunks to ChromaDB.")
    print("The vector database is ready.")

if __name__ == "__main__":
    main()