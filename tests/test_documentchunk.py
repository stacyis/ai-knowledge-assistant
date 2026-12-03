from uuid import UUID, uuid4

import pytest
from app.models import DocumentChunk


def test_create_documentchunk():
    id1 = uuid4()
    test = DocumentChunk(document_id=id1, text="блаблабла", chunk_index=6, page_number=8)

    assert type(test.id) is UUID
    assert test.document_id == id1
    assert test.text == "блаблабла"
    assert test.page_number == 8
    assert test.chunk_index == 6
    assert type(test.embedding) is list
    assert test.embedding == []

def test_correct_set_embedding():
    id1 = uuid4()
    test = DocumentChunk(document_id=id1, text="блаблабла", chunk_index=6, page_number=8)

    test.set_embedding([0.1, 0.4, 4, 0.6])

    assert test.embedding == [0.1, 0.4, 4, 0.6]

def test_set_embedding():
    id1 = uuid4()
    test = DocumentChunk(document_id=id1, text="блаблабла", chunk_index=6, page_number=8)
    with pytest.raises(ValueError):
        test.set_embedding([0.1, 4, 0.6])

def test_two_object():
    id1 = uuid4()
    id2 = uuid4()
    test1 = DocumentChunk(document_id=id1, text="блаблабла", chunk_index=6, page_number=8)
    test2 = DocumentChunk(document_id=id2, text="ffffffffffа", chunk_index=2, page_number=1)
    assert test1.embedding is not test2.embedding