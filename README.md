# Personal Knowledge Assistant

A RAG (retrieval-augmented generation) app that answers questions from your own notes and shows the sources it used.

## Features

- Answers based on the retrieved parts of your notes
- Source citations for each answer
- Section-aware chunking

## How it works

1. `chunker.py` splits the notes into chunks.
2. `vector_store.py` embeds the chunks with Gemini and stores them in ChromaDB.
3. `retriever.py` finds the chunks closest to your question.
4. `rag.py` asks Gemini to answer using those chunks.
5. `app.py` provides the Streamlit interface.

## Setup

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file with your Gemini API key:

   ```
   GEMINI_API_KEY=your_key_here
   ```

3. Put your notes in `data/notes.txt`.

4. Build the database, then start the app:

   ```bash
   python vector_store.py
   streamlit run app.py
   ```

Run `vector_store.py` again whenever the notes change.
