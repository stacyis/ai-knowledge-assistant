from app.rag.similarity import cosine_similarity
import numpy as np
import pytest
from app.rag.retriever import SemanticRetriever

def test_cosine_similarity(factory_chunk) -> None:
    first = factory_chunk(text="блаблабла", chunk_index=1, page_number=1, embedding = [0.8, 0.6, 0, 0])
    second = factory_chunk(text="второй чанк супер класс", chunk_index=2, page_number=1, embedding = [0.6, 0.8, 0, 0])

    score = cosine_similarity(first.embedding, second.embedding)

    assert score == 0.96

def test_zero_vector(factory_chunk) -> None:
    first = factory_chunk(text="блаблабла", chunk_index=1, page_number=1, embedding = [0, 0, 0, 0])
    second = factory_chunk(text="второй чанк супер класс", chunk_index=2, page_number=1, embedding = [0.6, 0.8, 0, 0])

    with pytest.raises(ValueError):
        cosine_similarity(first.embedding, second.embedding)

def test_top_k(array_chunks) -> None:
    retr = SemanticRetriever()
    query = [0.8, 0.6, 0, 0]
    results = retr.search(query, array_chunks, top_k=2, min_score=0.95)

    assert len(results) == 2
    assert results[0].chunk.text == "Восстановление связи с контроллером после сбоя"
    assert results[1].chunk.text == "Диагностика сетевого подключения управляющего блока"

def test_insufficient_context(array_chunks) -> None:
    retr = SemanticRetriever()
    query = [0.8, 0.6, 0, 0]
    results = retr.search(query, array_chunks, top_k=2, min_score=0.9995)

    assert len(results) == 0

def test_skip_unindexed_chunks(array_chunks) -> None:
    retr = SemanticRetriever()
    query = [0.8, 0.6, 0, 0]
    results = retr.search(query, array_chunks, top_k=2, min_score=0)

    assert array_chunks[5] not in results