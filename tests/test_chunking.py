from src.ingestion.chunking import chunk_text


def test_texte_vide():
    assert chunk_text("") == []


def test_chevauchement():
    chunks = chunk_text("a" * 50 + "b" * 50, chunk_size=60, overlap=20)
    assert len(chunks) == 2
    assert chunks[0][-20:] == chunks[1][:20]
