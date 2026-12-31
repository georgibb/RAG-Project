import os
from google import genai
from google.genai import types
from retriever import search_database
from dotenv import load_dotenv

load_dotenv()

NO_INFO_MESSAGE = "I'm sorry, but I don't have that information in my notes."

SYSTEM_INSTRUCTION = f"""You are a personal AI assistant designed to answer questions based on your own notes.
Your task is to read the provided [Context] and answer the [Question].

RULES:
1. Answer ONLY using the information from the Context.
2. If you cannot find the answer in the Context, simply say: "{NO_INFO_MESSAGE}" Don't make it up!
3. Formulate the answer naturally and concisely."""

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("GEMINI_API_KEY is not set.")
    raise ValueError("Please set your GEMINI_API_KEY in the terminal.")

client = genai.Client(api_key=api_key)



def ask_assistant(question):
    print(f"Question: {question}")

    results = search_database(question, n_results=3)

    documents = results['documents'][0]
    metadatas = results['metadatas'][0]

    context_text = "\n\n---\n\n".join(documents)

    citation_text = "\n\n".join(
        f"[{m.get('source', 'notes.txt')} — chunk {m.get('chunk_index', '?')}]\n{d}"
        for d, m in zip(documents, metadatas)
    )

    prompt = f"[Context]:\n{context_text}\n\n[Question]:\n{question}"

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(temperature=0),
        )
    except Exception as e:
        raise RuntimeError(f"Failed to generate answer: {e}")

    return response.text or NO_INFO_MESSAGE, citation_text