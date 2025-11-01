"""Herramientas de hermenéutica para interpretación bíblica."""

from typing import Dict, List
from ..models.bible_text import BibleVerse


class HermeneuticsTools:
    """Herramientas para la interpretación hermenéutica de textos bíblicos."""

    @staticmethod
    def analyze_context(verse: BibleVerse) -> Dict[str, str]:
        """
        Analiza el contexto histórico, cultural y literario de un versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Diccionario con análisis contextual
        """
        context = {
            "historico": "",
            "cultural": "",
            "literario": "",
        }

        # Análisis histórico basado en el libro
        if verse.testament == "Antiguo":
            if verse.book in ["Génesis", "Éxodo", "Levítico", "Números", "Deuteronomio"]:
                context["historico"] = (
                    "Pentateuco: Escrito durante el período mosaico (aprox. 1400-1200 a.C.). "
                    "Contexto de formación del pueblo de Israel y establecimiento de la ley."
                )
            elif verse.book in ["Salmos", "Proverbios", "Eclesiastés", "Cantares"]:
                context["historico"] = (
                    "Literatura sapiencial: Período del reino unido y dividido (1000-586 a.C.). "
                    "Contexto de adoración y enseñanza práctica."
                )
            elif verse.book in ["Isaías", "Jeremías", "Ezequiel", "Daniel"]:
                context["historico"] = (
                    "Profetas mayores: Período de crisis nacional y exilio (740-530 a.C.). "
                    "Contexto de juicio, esperanza mesiánica y restauración."
                )
        else:  # Nuevo Testamento
            if verse.book in ["Mateo", "Marcos", "Lucas", "Juan"]:
                context["historico"] = (
                    "Evangelios: Escritos en el siglo I d.C. (50-90 d.C.). "
                    "Contexto del ministerio de Jesús bajo ocupación romana."
                )
            elif verse.book == "Hechos":
                context["historico"] = (
                    "Historia de la iglesia primitiva (30-62 d.C.). "
                    "Contexto de expansión del cristianismo en el Imperio Romano."
                )
            elif verse.book in ["Romanos", "1 Corintios", "2 Corintios", "Gálatas", "Efesios"]:
                context["historico"] = (
                    "Epístolas paulinas: Escritas durante los viajes misioneros de Pablo (50-67 d.C.). "
                    "Contexto de establecimiento de iglesias gentiles."
                )

        # Análisis cultural
        if verse.original_language == "hebreo":
            context["cultural"] = (
                "Cultura hebrea: Sociedad patriarcal, agrícola, con fuerte énfasis en la familia "
                "y la comunidad. Cosmovisión monoteísta centrada en el pacto con Dios."
            )
        elif verse.original_language == "arameo":
            context["cultural"] = (
                "Cultura aramea: Período de influencia persa y babilónica. "
                "Contexto de exilio y preservación de la identidad judía."
            )
        elif verse.original_language == "griego":
            context["cultural"] = (
                "Cultura greco-romana: Sociedad helenística con influencia romana. "
                "Contexto de diversidad cultural, filosofía griega y pax romana."
            )

        # Análisis literario
        context["literario"] = HermeneuticsTools.identify_literary_genre(verse)

        return context

    @staticmethod
    def identify_literary_genre(verse: BibleVerse) -> str:
        """
        Identifica el género literario del versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Descripción del género literario
        """
        genres = {
            "Génesis": "Narrativa histórica y genealogías",
            "Éxodo": "Narrativa histórica y ley",
            "Salmos": "Poesía lírica y adoración",
            "Proverbios": "Literatura sapiencial y proverbios",
            "Isaías": "Profecía poética",
            "Jeremías": "Profecía y lamento",
            "Daniel": "Profecía apocalíptica y narrativa",
            "Esdras": "Narrativa histórica con documentos arameos",
            "Mateo": "Evangelio narrativo con énfasis judío",
            "Juan": "Evangelio teológico",
            "Romanos": "Epístola doctrinal",
            "1 Corintios": "Epístola pastoral",
            "Filipenses": "Epístola personal",
            "Hebreos": "Tratado teológico",
            "Santiago": "Epístola práctica",
            "Efesios": "Epístola doctrinal y práctica",
        }

        genre = genres.get(verse.book, "Género mixto")
        return f"{genre}. Este género requiere interpretación considerando su estilo literario específico."

    @staticmethod
    def identify_figures_of_speech(verse: BibleVerse) -> List[str]:
        """
        Identifica posibles figuras retóricas en el versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Lista de figuras retóricas identificadas
        """
        figures = []
        text_lower = verse.text.lower()

        # Metáforas comunes
        if any(word in text_lower for word in ["pastor", "oveja", "rebaño"]):
            figures.append("Metáfora pastoral: Representa el cuidado y guía divina")

        if any(word in text_lower for word in ["luz", "lámpara", "resplandor"]):
            figures.append("Metáfora de luz: Representa verdad, guía o presencia divina")

        if any(word in text_lower for word in ["roca", "fortaleza", "refugio"]):
            figures.append("Metáfora de protección: Representa seguridad en Dios")

        # Símiles
        if "como" in text_lower:
            figures.append("Símil: Comparación explícita usando 'como'")

        # Antropomorfismo
        if any(word in text_lower for word in ["mano de dios", "ojos de", "brazo de"]):
            figures.append("Antropomorfismo: Atribución de características humanas a Dios")

        # Paralelismo (común en poesía hebrea)
        if verse.book in ["Salmos", "Proverbios", "Isaías"]:
            figures.append("Posible paralelismo hebreo: Repetición de ideas con variación")

        # Hipérbole
        if any(word in text_lower for word in ["todos", "nada", "siempre", "jamás", "nunca"]):
            figures.append("Posible hipérbole: Exageración para énfasis")

        if not figures:
            figures.append("Lenguaje literal o figuras no identificadas automáticamente")

        return figures

    @staticmethod
    def apply_hermeneutical_principles(verse: BibleVerse) -> Dict[str, str]:
        """
        Aplica principios hermenéuticos fundamentales al versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Diccionario con principios aplicados
        """
        principles = {}

        # Principio de interpretación literal
        principles["literal"] = (
            "Interpretar el texto en su sentido natural y obvio, "
            "considerando el género literario y las figuras retóricas."
        )

        # Principio de contexto
        principles["contexto"] = (
            f"Considerar el contexto inmediato (capítulo {verse.chapter}), "
            f"el contexto del libro ({verse.book}), y el contexto bíblico general."
        )

        # Principio de comparación escritural
        principles["comparacion"] = (
            "Comparar este pasaje con otros textos bíblicos relacionados. "
            "La Escritura interpreta la Escritura."
        )

        # Principio histórico-cultural
        principles["historico_cultural"] = (
            f"Entender el texto en su contexto original ({verse.original_language}, "
            f"{verse.testament} Testamento) antes de aplicarlo hoy."
        )

        # Principio cristocéntrico
        if verse.testament == "Antiguo":
            principles["cristocentrico"] = (
                "Buscar cómo este texto apunta o se cumple en Cristo, "
                "considerando la revelación progresiva."
            )
        else:
            principles["cristocentrico"] = (
                "Interpretar a la luz de la persona y obra de Cristo, "
                "centro del Nuevo Testamento."
            )

        return principles

    @staticmethod
    def generate_interpretation_summary(verse: BibleVerse) -> str:
        """
        Genera un resumen completo de interpretación hermenéutica.

        Args:
            verse: Versículo a analizar

        Returns:
            Resumen de interpretación
        """
        summary = f"=== ANÁLISIS HERMENÉUTICO ===\n\n"
        summary += f"Versículo: {verse.get_reference()}\n"
        summary += f"Texto: {verse.text}\n\n"

        # Contexto
        context = HermeneuticsTools.analyze_context(verse)
        summary += "--- CONTEXTO ---\n"
        summary += f"Histórico: {context['historico']}\n\n"
        summary += f"Cultural: {context['cultural']}\n\n"
        summary += f"Literario: {context['literario']}\n\n"

        # Figuras retóricas
        figures = HermeneuticsTools.identify_figures_of_speech(verse)
        summary += "--- FIGURAS RETÓRICAS ---\n"
        for i, figure in enumerate(figures, 1):
            summary += f"{i}. {figure}\n"
        summary += "\n"

        # Principios hermenéuticos
        principles = HermeneuticsTools.apply_hermeneutical_principles(verse)
        summary += "--- PRINCIPIOS HERMENÉUTICOS ---\n"
        for key, value in principles.items():
            summary += f"• {key.replace('_', ' ').title()}: {value}\n\n"

        return summary
