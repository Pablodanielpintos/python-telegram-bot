"""Modelo para representar notas de estudio bíblico."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class StudyNote:
    """Representa una nota de estudio bíblico."""

    verse_reference: str
    title: str
    content: str
    category: str  # "hermenéutica", "exégesis", "homilética"
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None

    def __str__(self) -> str:
        """Retorna una representación en string de la nota."""
        return (
            f"[{self.category.upper()}] {self.title}\n"
            f"Referencia: {self.verse_reference}\n"
            f"Fecha: {self.created_at.strftime('%Y-%m-%d %H:%M')}\n"
            f"Contenido: {self.content}"
        )

    def add_tag(self, tag: str) -> None:
        """Agrega una etiqueta a la nota."""
        if tag not in self.tags:
            self.tags.append(tag)
            self.updated_at = datetime.now()

    def update_content(self, new_content: str) -> None:
        """Actualiza el contenido de la nota."""
        self.content = new_content
        self.updated_at = datetime.now()

    def get_summary(self) -> str:
        """Retorna un resumen de la nota."""
        content_preview = (
            self.content[:100] + "..." if len(self.content) > 100 else self.content
        )
        tags_str = ", ".join(self.tags) if self.tags else "Sin etiquetas"
        return (
            f"{self.verse_reference} - {self.title}\n"
            f"Categoría: {self.category} | Tags: {tags_str}\n"
            f"{content_preview}"
        )
