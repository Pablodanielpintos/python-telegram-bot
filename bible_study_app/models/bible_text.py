"""Modelo para representar versículos bíblicos."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class BibleVerse:
    """Representa un versículo de la Biblia."""

    book: str
    chapter: int
    verse: int
    text: str
    testament: str  # "Antiguo" o "Nuevo"
    original_language: str  # "hebreo", "arameo", "griego"

    def __str__(self) -> str:
        """Retorna una representación en string del versículo."""
        return f"{self.book} {self.chapter}:{self.verse} - {self.text}"

    def get_reference(self) -> str:
        """Retorna la referencia del versículo."""
        return f"{self.book} {self.chapter}:{self.verse}"

    def get_full_info(self) -> str:
        """Retorna información completa del versículo."""
        return (
            f"Referencia: {self.get_reference()}\n"
            f"Testamento: {self.testament}\n"
            f"Idioma Original: {self.original_language}\n"
            f"Texto: {self.text}"
        )
