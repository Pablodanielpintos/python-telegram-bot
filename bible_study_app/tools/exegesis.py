"""Herramientas de exégesis para análisis crítico de textos bíblicos."""

from typing import Dict, List, Optional
from ..models.bible_text import BibleVerse
from ..data.lexicon import search_lexicon, get_translations_by_language


class ExegesisTools:
    """Herramientas para el análisis exegético de textos bíblicos."""

    @staticmethod
    def grammatical_analysis(verse: BibleVerse) -> Dict[str, str]:
        """
        Realiza un análisis gramatical del versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Diccionario con análisis gramatical
        """
        analysis = {
            "idioma_original": verse.original_language,
            "estructura": "",
            "tiempos_verbales": "",
            "observaciones": "",
        }

        if verse.original_language == "hebreo":
            analysis["estructura"] = (
                "El hebreo bíblico usa una estructura VSO (Verbo-Sujeto-Objeto) típicamente. "
                "Los verbos hebreos expresan aspecto (perfecto/imperfecto) más que tiempo."
            )
            analysis["tiempos_verbales"] = (
                "Perfecto: acción completa. Imperfecto: acción incompleta o continua. "
                "Imperativo: mandato. Infinitivo: forma nominal del verbo."
            )
            analysis["observaciones"] = (
                "El hebreo usa paralelismo poético extensivamente. "
                "Las preposiciones y partículas son cruciales para el significado."
            )

        elif verse.original_language == "arameo":
            analysis["estructura"] = (
                "El arameo bíblico es similar al hebreo pero con influencias persas. "
                "Estructura generalmente VSO con algunas variaciones."
            )
            analysis["tiempos_verbales"] = (
                "Sistema verbal similar al hebreo con perfecto e imperfecto. "
                "Uso de participios para expresar acción continua."
            )
            analysis["observaciones"] = (
                "El arameo aparece principalmente en Daniel y Esdras. "
                "Lenguaje diplomático del período persa."
            )

        elif verse.original_language == "griego":
            analysis["estructura"] = (
                "El griego koiné usa una estructura más flexible (SVO común pero variable). "
                "Rico sistema de casos (nominativo, genitivo, dativo, acusativo)."
            )
            analysis["tiempos_verbales"] = (
                "Presente: acción continua. Aoristo: acción puntual. Perfecto: acción completa con resultados. "
                "Imperfecto: acción continua en el pasado. Futuro: acción venidera."
            )
            analysis["observaciones"] = (
                "El griego es muy preciso en matices teológicos. "
                "El uso de artículos definidos es significativo. Los modos verbales (indicativo, subjuntivo, "
                "imperativo, optativo) expresan diferentes actitudes hacia la acción."
            )

        return analysis

    @staticmethod
    def word_study(verse: BibleVerse, word: str) -> Optional[str]:
        """
        Realiza un estudio de palabra específica en el versículo.

        Args:
            verse: Versículo que contiene la palabra
            word: Palabra a estudiar

        Returns:
            Análisis de la palabra o None si no se encuentra
        """
        # Buscar en el léxico
        translations = search_lexicon(word)

        if not translations:
            return f"No se encontró información léxica para '{word}' en la base de datos."

        result = f"=== ESTUDIO DE PALABRA: {word} ===\n\n"

        for translation in translations:
            if translation.language == verse.original_language:
                result += f"Palabra original: {translation.original_word}\n"
                result += f"Transliteración: {translation.transliteration}\n"
                result += f"Significado: {translation.meaning}\n"

                if translation.strong_number:
                    result += f"Strong's: {translation.strong_number}\n"

                if translation.grammatical_info:
                    result += f"Información gramatical: {translation.grammatical_info}\n"

                if translation.usage_examples:
                    result += "\nEjemplos de uso:\n"
                    for example in translation.usage_examples:
                        result += f"  • {example}\n"

                result += "\n"

        return result

    @staticmethod
    def compare_translations(verse: BibleVerse) -> str:
        """
        Compara diferentes aspectos de traducción del versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Comparación de traducciones
        """
        comparison = f"=== COMPARACIÓN DE TRADUCCIONES ===\n\n"
        comparison += f"Versículo: {verse.get_reference()}\n"
        comparison += f"Idioma original: {verse.original_language}\n\n"

        comparison += "--- VERSIÓN ACTUAL ---\n"
        comparison += f"{verse.text}\n\n"

        comparison += "--- CONSIDERACIONES DE TRADUCCIÓN ---\n"

        if verse.original_language == "hebreo":
            comparison += (
                "• El hebreo tiene palabras con múltiples significados según contexto\n"
                "• Los nombres divinos (YHWH, Elohim, Adonai) se traducen de diferentes formas\n"
                "• El hebreo carece de tiempos verbales como en español\n"
                "• Las metáforas y modismos hebreos requieren interpretación cultural\n"
            )
        elif verse.original_language == "arameo":
            comparison += (
                "• El arameo tiene cognados con el hebreo pero con matices diferentes\n"
                "• Lenguaje más directo y menos poético que el hebreo\n"
                "• Influencias persas en vocabulario y expresiones\n"
            )
        elif verse.original_language == "griego":
            comparison += (
                "• El griego koiné es muy preciso en matices teológicos\n"
                "• Palabras como 'agape', 'phileo' tienen distinciones importantes\n"
                "• Los tiempos verbales griegos son más específicos que en español\n"
                "• El uso de artículos definidos puede cambiar el significado\n"
            )

        comparison += "\n--- PALABRAS CLAVE PARA ESTUDIO ---\n"
        # Identificar palabras clave en el versículo
        key_words = ExegesisTools._identify_key_words(verse)
        for word in key_words:
            comparison += f"• {word}\n"

        return comparison

    @staticmethod
    def _identify_key_words(verse: BibleVerse) -> List[str]:
        """
        Identifica palabras clave teológicas en el versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Lista de palabras clave
        """
        theological_keywords = [
            "dios",
            "señor",
            "jehová",
            "cristo",
            "espíritu",
            "amor",
            "fe",
            "gracia",
            "salvación",
            "pecado",
            "justicia",
            "reino",
            "vida",
            "muerte",
            "resurrección",
            "evangelio",
            "iglesia",
            "palabra",
            "verdad",
            "paz",
            "poder",
            "gloria",
        ]

        text_lower = verse.text.lower()
        found_keywords = []

        for keyword in theological_keywords:
            if keyword in text_lower:
                found_keywords.append(keyword.capitalize())

        return found_keywords if found_keywords else ["Analizar palabras principales del texto"]

    @staticmethod
    def contextual_analysis(verse: BibleVerse) -> str:
        """
        Analiza el contexto inmediato y amplio del versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Análisis contextual
        """
        analysis = f"=== ANÁLISIS CONTEXTUAL ===\n\n"
        analysis += f"Versículo: {verse.get_reference()}\n\n"

        analysis += "--- CONTEXTO INMEDIATO ---\n"
        analysis += (
            f"Para entender completamente {verse.get_reference()}, es esencial leer:\n"
            f"• Los versículos anteriores (contexto precedente)\n"
            f"• Los versículos siguientes (contexto subsecuente)\n"
            f"• Todo el capítulo {verse.chapter} de {verse.book}\n\n"
        )

        analysis += "--- CONTEXTO DEL LIBRO ---\n"
        analysis += f"Libro: {verse.book}\n"
        analysis += ExegesisTools._get_book_context(verse.book)
        analysis += "\n"

        analysis += "--- CONTEXTO CANÓNICO ---\n"
        analysis += (
            f"Este versículo es parte del {verse.testament} Testamento.\n"
            "Considerar:\n"
            "• Cómo se relaciona con el plan redentor de Dios\n"
            "• Referencias cruzadas con otros libros bíblicos\n"
            "• Cumplimiento o anticipación profética\n"
        )

        return analysis

    @staticmethod
    def _get_book_context(book: str) -> str:
        """
        Proporciona contexto del libro bíblico.

        Args:
            book: Nombre del libro

        Returns:
            Contexto del libro
        """
        book_contexts = {
            "Génesis": "Libro de los orígenes: creación, caída, patriarcas. Tema: Comienzos y promesas.",
            "Salmos": "Himnario de Israel: adoración, lamento, acción de gracias. Tema: Relación con Dios.",
            "Proverbios": "Sabiduría práctica para la vida. Tema: Temor de Jehová es el principio de la sabiduría.",
            "Isaías": "Profecía de juicio y esperanza mesiánica. Tema: Salvación de Jehová.",
            "Jeremías": "Profeta del juicio y nuevo pacto. Tema: Fidelidad de Dios a pesar de la infidelidad humana.",
            "Daniel": "Profecía apocalíptica y fidelidad en el exilio. Tema: Soberanía de Dios sobre las naciones.",
            "Esdras": "Restauración del templo y la ley. Tema: Renovación espiritual.",
            "Mateo": "Jesús como Mesías y Rey de Israel. Tema: Cumplimiento de las profecías.",
            "Juan": "Jesús como Hijo de Dios y Verbo encarnado. Tema: Vida eterna en Cristo.",
            "Romanos": "Evangelio de la justificación por fe. Tema: Justicia de Dios revelada.",
            "1 Corintios": "Problemas de la iglesia y soluciones prácticas. Tema: Unidad y santidad.",
            "Filipenses": "Gozo en Cristo a pesar de las circunstancias. Tema: Contentamiento en Cristo.",
            "Efesios": "Iglesia como cuerpo de Cristo. Tema: Unidad y propósito de la iglesia.",
            "Hebreos": "Superioridad de Cristo sobre el antiguo pacto. Tema: Cristo es mejor.",
            "Santiago": "Fe práctica y obras. Tema: Fe genuina produce obras.",
        }

        return book_contexts.get(
            book, "Estudiar el propósito, autor, fecha y tema principal del libro."
        )

    @staticmethod
    def generate_exegesis_report(verse: BibleVerse) -> str:
        """
        Genera un reporte completo de exégesis.

        Args:
            verse: Versículo a analizar

        Returns:
            Reporte de exégesis completo
        """
        report = f"{'=' * 60}\n"
        report += f"REPORTE DE EXÉGESIS\n"
        report += f"{'=' * 60}\n\n"

        report += f"Referencia: {verse.get_reference()}\n"
        report += f"Texto: {verse.text}\n"
        report += f"Testamento: {verse.testament}\n"
        report += f"Idioma Original: {verse.original_language}\n\n"

        # Análisis gramatical
        grammar = ExegesisTools.grammatical_analysis(verse)
        report += f"{'=' * 60}\n"
        report += "1. ANÁLISIS GRAMATICAL\n"
        report += f"{'=' * 60}\n"
        for key, value in grammar.items():
            report += f"\n{key.replace('_', ' ').title()}:\n{value}\n"

        # Análisis contextual
        report += f"\n{'=' * 60}\n"
        report += "2. ANÁLISIS CONTEXTUAL\n"
        report += f"{'=' * 60}\n"
        report += ExegesisTools.contextual_analysis(verse)

        # Comparación de traducciones
        report += f"\n{'=' * 60}\n"
        report += "3. CONSIDERACIONES DE TRADUCCIÓN\n"
        report += f"{'=' * 60}\n"
        report += ExegesisTools.compare_translations(verse)

        return report
