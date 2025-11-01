"""Modelo para representar traducciones de palabras bíblicas."""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Translation:
    """Representa una traducción de una palabra o frase bíblica."""

    original_word: str
    language: str  # "hebreo", "arameo", "griego"
    transliteration: str
    meaning: str
    strong_number: Optional[str] = None
    grammatical_info: Optional[str] = None
    usage_examples: Optional[List[str]] = None

    def __str__(self) -> str:
        """Retorna una representación en string de la traducción."""
        result = f"{self.original_word} ({self.transliteration})\n"
        result += f"Idioma: {self.language}\n"
        result += f"Significado: {self.meaning}"
        if self.strong_number:
            result += f"\nStrong's: {self.strong_number}"
        if self.grammatical_info:
            result += f"\nInfo Gramatical: {self.grammatical_info}"
        return result

    def get_detailed_info(self) -> str:
        """Retorna información detallada de la traducción."""
        info = str(self)
        if self.usage_examples:
            info += "\n\nEjemplos de uso:"
            for i, example in enumerate(self.usage_examples, 1):
                info += f"\n  {i}. {example}"
        return info
