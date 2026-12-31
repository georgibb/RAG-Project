import re

def read_notes(file_path):
    """Read the content of the file and return it as text."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        print(f"File {file_path} was read successfully.")
        return content
    except FileNotFoundError:
        print(f"Error: File {file_path} does not exist.")
        return None

def split_sentences(text, chunk_size=500, overlap=50):
    """
    Divides text into chunks along sentence boundaries so chunks
    don't get cut off mid-word/mid-sentence.
    """
    if not text:
        return []

    sentences = re.split(r'(?<=[.!?])\s+|\n+', text.strip())
    chunks, current = [], ""

    for sentence in sentences:
        if len(current) + len(sentence) + 1 > chunk_size and current:
            chunks.append(current.strip())
            # запазваме малко overlap от края на предишния chunk
            tail = current[-overlap:].split(" ", 1)[-1]
            current = tail + " " + sentence
        else:
            current = (current + " " + sentence).strip()

    if current.strip():
        chunks.append(current.strip())

    return chunks

def chunk_text(text, chunk_size=500, overlap=50):
    """Chunk each numbered section separately and repeat its heading in every chunk."""
    if not text:
        return []

    chunks = []
    for section in re.split(r'\n(?=\d+\. [A-Z])', text.strip()):
        heading, _, body = section.partition("\n")
        if not re.match(r'\d+\. ', heading):
            heading, body = "", section
        room = chunk_size - len(heading) - 1
        for chunk in split_sentences(body, room, overlap):
            chunks.append(f"{heading}\n{chunk}".strip())
    return chunks

if __name__ == "__main__":
    file_path = "data/notes.txt"
    raw_text = read_notes(file_path)

    if raw_text:
        all_chunks = chunk_text(raw_text, chunk_size=500, overlap=50)
        print(f"\nTotal number of chunks: {len(all_chunks)}\n")
        for i, chunk in enumerate(all_chunks):
            print(f"=== Chunk {i+1} ({len(chunk)} characters) ===")
            print(chunk)
            print("-" * 50)