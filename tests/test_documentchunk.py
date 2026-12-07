from uuid import UUID, uuid4

import pytest
from app.models import DocumentChunk


def test_create_documentchunk(sample_chunk: DocumentChunk):
    assert type(sample_chunk.id) is UUID
    assert type(sample_chunk.document_id) is UUID
    assert sample_chunk.text == ",kf,kf,kf,kf"
    assert sample_chunk.page_number == 2
    assert sample_chunk.chunk_index == 7
    assert type(sample_chunk.embedding) is list
    assert sample_chunk.embedding == []

def test_correct_set_embedding(sample_chunk: DocumentChunk):
    sample_chunk.set_embedding([0.1, 0.4, 4, 0.6])

    assert sample_chunk.embedding == [0.1, 0.4, 4, 0.6]

def test_set_embedding(sample_chunk: DocumentChunk):
    with pytest.raises(ValueError):
        sample_chunk.set_embedding([0.1, 4, 0.6])

def test_two_object(factory_chunk) -> None:

    first = factory_chunk(text="блаблабла", chunk_index=6, page_number=8, embedding = [0.1, 1, 0.4, 2])
    second = factory_chunk(text="ffffffffffа", chunk_index=2, page_number=1, embedding=[])
    
    assert first.embedding is not second.embedding  
    assert first.id != second.id
