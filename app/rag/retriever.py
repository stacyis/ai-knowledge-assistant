from app.models import DocumentChunk
import numpy as np
from .similarity import cosine_similarity
from uuid import uuid4

class SearchResult:
    def __init__(self, chunk: DocumentChunk, score: float) -> None:
        self.chunk = chunk
        self.score = score

class SemanticRetriever:
    def _validate_value_embed(self, value: float):
        if type(value) is not float:
            raise TypeError("Value must be a float")
        if not np.isfinite(value):
            raise ValueError("Value must be finite")

    def _validate_embedding(self, embed: list[float]) -> None:
        if not isinstance(embed, list):
            raise TypeError("Embedding must be a list")
        for value in embed:
            self._validate_value_embed(value)

    def search(self, 
               query_embedding: list[float], 
               chunks: list[DocumentChunk], 
               top_k: int = 3, 
               min_score: float = 0.5) -> list[SearchResult]:
        if type(top_k) is not int:
            raise TypeError("top_k должно быть целым числом.")
        if top_k < 0:
            raise ValueError("top_k должно быть больше 0.")
        if (min_score < -1) or (min_score > 1):
            raise ValueError("min_score должно быть меньше 1 и больше -1.") 
        self._validate_embedding(query_embedding)

        matches: list[SearchResult] = []

        for chunk in chunks:
            if not chunk.embedding:
                continue

            query_array = np.asarray(query_embedding, dtype=float)
            chunk_array = np.asarray(chunk.embedding, dtype=float)
            score = cosine_similarity(query_array, chunk_array)
            if score >= min_score:
                matches.append(SearchResult(chunk, score))
        
        matches.sort(key=lambda result: result.score, reverse=True)

        return matches[:top_k]

chunks = [
    DocumentChunk(document_id=uuid4(), text="Восстановление связи с контроллером после сбоя", chunk_index=1, embedding=[0.9, 0.4, 0, 0]),
    DocumentChunk(document_id=uuid4(), text="Диагностика сетевого подключения управляющего блока", chunk_index=1, embedding=[0.6, 0.8, 0, 0]),
    DocumentChunk(document_id=uuid4(), text="Контроль заряда аккумуляторной батареи", chunk_index=1, embedding=[0.1, 0.1, 0.9, 0.3]),
    DocumentChunk(document_id=uuid4(), text="Настройка механической нагрузки двигателя", chunk_index=1, embedding=[0.2, 0.1, 0.8, 0.5]),
    DocumentChunk(document_id=uuid4(), text="Общие сведения об оборудовании", chunk_index=1, embedding=[0.5, 0.5, 0.5, 0.5]),
    DocumentChunk(document_id=uuid4(), text="Неиндексированная запись", chunk_index=1, embedding=[])
]

query_embedding = [0.8, 0.6, 0.0, 0.0]
retriever = SemanticRetriever()
results = retriever.search(query_embedding, chunks, 
                                   top_k=2, min_score=0.6)

for res in results:
    print(f"{res.chunk.text}: {res.score:.4f}")