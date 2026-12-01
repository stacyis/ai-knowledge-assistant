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
        if not isinstance(self.motor_name, str):
            raise TypeError("Motor name must be a string")

        self.motor_name = self.motor_name.strip()

        if not self.motor_name:
            raise ValueError("Motor name cannot be empty")

        if not isinstance(self.test_id, UUID):
            raise TypeError("Test ID must be a UUID")

        if self.comment is not None:
            if not isinstance(self.comment, str):
                raise TypeError("Comment must be a string")

        if not isinstance(self.measurements, list):
            raise TypeError("Measurements must be a list")

        for value in self.measurements:
            self._validate_measurement(value)

        self.measurements = self.measurements.copy()
