def chunk_text(text, chunk_size=1000, overlap=200):
    text = " ".join(text.split())
    if not text:
        return []
    chunks = []
    step = chunk_size - overlap
    for start in range(0, len(text), step):
        chunks.append(text[start : start + chunk_size])
        if start + chunk_size >= len(text):
            break
    return chunks
