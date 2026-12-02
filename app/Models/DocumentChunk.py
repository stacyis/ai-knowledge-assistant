from dataclasses import dataclass, field
from typing import ClassVar
from uuid import UUID, uuid4
from math import isfinite

@dataclass
class DocumentChunk:
    document_id: UUID
    text: str
    chunk_index: int
    id: UUID = field(default_factory=uuid4)
    page_number: int | None = None
    embedding: list[float] = field(default_factory=list)

    EMBEDDING_DIM: ClassVar[int] = 4

    def __post_init__(self) -> None:
        if not isinstance(self.text, str):
            raise TypeError("Text must be a string")
        self.text = self.text.strip()
        if not self.text:
            raise ValueError("Text name cannot be empty")
        
        if type(self.chunk_index) is not int:
            raise TypeError("Chunk index must be a integer")
        if self.chunk_index < 0:
            raise ValueError("Chunk index must be a positive")

        if not isinstance(self.document_id, UUID):
            raise TypeError("Document ID must be a UUID")
        
        if not isinstance(self.id, UUID):
            raise TypeError("ID must be a UUID")

        if self.page_number is not None:
            if type(self.page_number) is not int:
                raise TypeError("Page number must be a integer")
            if self.page_number <= 0:
                raise ValueError("Page number must be a positive")
        
        self._validate_embed(self.embedding)    

        self.embedding = self.embedding.copy()
    
    def _validate_embed(self, embed: list, k: bool = False):
        if not isinstance(embed, list):
            raise TypeError("Embedding must be a list")
        if k:
            if (len(embed) != self.EMBEDDING_DIM): 
                raise ValueError("Value is over ")
        else:
            if (len(embed) != self.EMBEDDING_DIM) and (len(embed) != 0): 
                raise ValueError("Value is over ")
        for value in embed:
            self._validate_value_embed(value)

    def _validate_value_embed(self, value: float):
        if type(value) not in (float, int):
            raise TypeError("Value must be a integer")
        if not isfinite(value):
            raise ValueError("Value must be finite")
    

    def set_embedding(self, embed: list[float]):
        self._validate_embed(embed, True)
        
        self.embedding = embed.copy()


    def is_indexed(self) -> bool:
        if self.embedding is None:
            return False
        if len(self.embedding) != self.EMBEDDING_DIM:
            return False
        
        return True

    def get_preview(self, max_len: int) -> str:
        if type(max_len) is not int:
            raise TypeError("Max len must be a int")
        if (max_len <= 0):
            raise ValueError("Крч не будь кривым")

        return self.text[:max_len]


document_id = uuid4()

chunk = DocumentChunk(
    document_id=document_id,
    text="Инструкция по эксплуатации контроллера.",
    chunk_index=0,
    page_number=12
)

print(chunk.is_indexed())
# False

chunk.set_embedding([0.1, 0.3, 0.7, 0.2])

print(chunk.is_indexed())
# True

print(chunk.get_preview(10))
# Инструкция


