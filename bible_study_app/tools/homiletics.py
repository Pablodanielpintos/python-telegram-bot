"""Herramientas de homilética para preparación de sermones y enseñanzas."""

from typing import Dict, List
from ..models.bible_text import BibleVerse


class HomileticsTools:
    """Herramientas para la preparación homilética de sermones y enseñanzas."""

    @staticmethod
    def identify_main_themes(verse: BibleVerse) -> List[str]:
        """
        Identifica los temas principales del versículo.

        Args:
            verse: Versículo a analizar

        Returns:
            Lista de temas principales
        """
        themes = []
        text_lower = verse.text.lower()

        # Temas teológicos
        theme_keywords = {
            "Soberanía de Dios": ["creó", "dios", "jehová", "señor", "todopoderoso"],
            "Amor de Dios": ["amó", "amor", "misericordia", "gracia", "bondad"],
            "Salvación": ["salvos", "salvación", "redención", "liberación"],
            "Fe y Confianza": ["fe", "creer", "confiar", "fíate", "esperan"],
            "Obediencia": ["mandamiento", "ley", "obedecer", "guardar"],
            "Adoración": ["alabar", "adorar", "glorificar", "honrar"],
            "Provisión Divina": ["dará", "proveerá", "suplirá", "faltará", "sustento"],
            "Esperanza": ["esperanza", "esperar", "promesa", "futuro"],
            "Poder de Dios": ["poder", "fuerza", "fortalece", "potencia"],
            "Reino de Dios": ["reino", "reinado", "dominio"],
            "Santidad": ["santo", "santidad", "puro", "limpio"],
            "Justicia": ["justicia", "justo", "rectitud"],
            "Paz": ["paz", "reposo", "descanso"],
            "Evangelio": ["evangelio", "buenas nuevas", "predicar"],
            "Discipulado": ["discípulos", "seguir", "enseñar"],
        }

        for theme, keywords in theme_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                themes.append(theme)

        if not themes:
            themes.append("Tema general: Analizar el mensaje central del texto")

        return themes

    @staticmethod
    def generate_sermon_outline(verse: BibleVerse) -> str:
        """
        Genera un bosquejo de sermón basado en el versículo.

        Args:
            verse: Versículo base para el sermón

        Returns:
            Bosquejo de sermón
        """
        outline = f"{'=' * 60}\n"
        outline += "BOSQUEJO DE SERMÓN\n"
        outline += f"{'=' * 60}\n\n"

        # Título sugerido
        themes = HomileticsTools.identify_main_themes(verse)
        main_theme = themes[0] if themes else "Mensaje Bíblico"
        outline += f"TÍTULO SUGERIDO: \"{main_theme} en {verse.book}\"\n\n"

        # Texto base
        outline += f"TEXTO BASE: {verse.get_reference()}\n"
        outline += f'"{verse.text}"\n\n'

        # Introducción
        outline += "I. INTRODUCCIÓN\n"
        outline += "   A. Contexto histórico y cultural\n"
        outline += f"      - Libro: {verse.book} ({verse.testament} Testamento)\n"
        outline += f"      - Idioma original: {verse.original_language}\n"
        outline += "   B. Relevancia contemporánea\n"
        outline += "      - ¿Por qué este texto es importante hoy?\n"
        outline += "   C. Pregunta o necesidad que aborda\n\n"

        # Cuerpo del sermón
        outline += "II. DESARROLLO (CUERPO DEL MENSAJE)\n"
        outline += "   A. Primer punto principal\n"
        outline += "      1. Explicación del texto\n"
        outline += "      2. Ilustración o ejemplo\n"
        outline += "      3. Aplicación práctica\n\n"
        outline += "   B. Segundo punto principal\n"
        outline += "      1. Profundización teológica\n"
        outline += "      2. Referencias cruzadas\n"
        outline += "      3. Aplicación a la vida diaria\n\n"
        outline += "   C. Tercer punto principal\n"
        outline += "      1. Implicaciones del texto\n"
        outline += "      2. Desafíos y oportunidades\n"
        outline += "      3. Llamado a la acción\n\n"

        # Conclusión
        outline += "III. CONCLUSIÓN\n"
        outline += "   A. Resumen de puntos principales\n"
        outline += "   B. Aplicación personal y comunitaria\n"
        outline += "   C. Llamado al compromiso\n"
        outline += "   D. Oración final\n\n"

        # Temas identificados
        outline += "TEMAS PRINCIPALES IDENTIFICADOS:\n"
        for i, theme in enumerate(themes, 1):
            outline += f"   {i}. {theme}\n"

        return outline

    @staticmethod
    def suggest_applications(verse: BibleVerse) -> List[str]:
        """
        Sugiere aplicaciones prácticas del versículo.

        Args:
            verse: Versículo a aplicar

        Returns:
            Lista de aplicaciones prácticas
        """
        applications = []
        text_lower = verse.text.lower()

        # Aplicaciones basadas en contenido
        if any(word in text_lower for word in ["amor", "amó", "amar"]):
            applications.append(
                "PERSONAL: Practicar el amor incondicional en relaciones diarias"
            )
            applications.append(
                "FAMILIAR: Demostrar amor sacrificial en el hogar"
            )
            applications.append(
                "COMUNITARIA: Servir a otros con amor genuino en la iglesia"
            )

        if any(word in text_lower for word in ["fe", "creer", "confiar"]):
            applications.append(
                "PERSONAL: Desarrollar confianza diaria en Dios a través de la oración"
            )
            applications.append(
                "PRÁCTICA: Tomar decisiones basadas en fe, no en temor"
            )
            applications.append(
                "TESTIMONIAL: Compartir experiencias de fidelidad de Dios"
            )

        if any(word in text_lower for word in ["poder", "fuerza", "fortalece"]):
            applications.append(
                "PERSONAL: Depender del poder de Dios en momentos de debilidad"
            )
            applications.append(
                "MINISTERIAL: Servir con la fortaleza que Dios provee"
            )
            applications.append(
                "TESTIMONIAL: Dar testimonio del poder transformador de Dios"
            )

        if any(word in text_lower for word in ["palabra", "ley", "mandamiento"]):
            applications.append(
                "PERSONAL: Establecer tiempo diario de lectura bíblica"
            )
            applications.append(
                "PRÁCTICA: Memorizar y meditar en las Escrituras"
            )
            applications.append(
                "COMUNITARIA: Participar en estudios bíblicos grupales"
            )

        if any(word in text_lower for word in ["orar", "oración", "pedir"]):
            applications.append(
                "PERSONAL: Desarrollar una vida de oración constante"
            )
            applications.append(
                "FAMILIAR: Establecer momentos de oración familiar"
            )
            applications.append(
                "COMUNITARIA: Participar en grupos de intercesión"
            )

        # Aplicaciones generales si no se identificaron específicas
        if not applications:
            applications.extend([
                "PERSONAL: Reflexionar en cómo este texto transforma mi vida",
                "RELACIONAL: Aplicar este principio en mis relaciones",
                "ESPIRITUAL: Permitir que este texto profundice mi fe",
                "PRÁCTICA: Identificar una acción concreta basada en este texto",
            ])

        return applications

    @staticmethod
    def generate_discussion_questions(verse: BibleVerse) -> List[str]:
        """
        Genera preguntas para discusión en grupos pequeños.

        Args:
            verse: Versículo base

        Returns:
            Lista de preguntas para discusión
        """
        questions = [
            f"1. ¿Qué nos enseña {verse.get_reference()} sobre el carácter de Dios?",
            "2. ¿Cuál es el contexto histórico y cultural de este pasaje?",
            "3. ¿Qué palabras o frases te llaman más la atención? ¿Por qué?",
            "4. ¿Cómo se relaciona este versículo con otros pasajes bíblicos?",
            "5. ¿Qué desafíos presenta este texto para nuestra vida actual?",
            "6. ¿Cómo podemos aplicar este principio en nuestra vida diaria?",
            "7. ¿Qué cambios necesitamos hacer en respuesta a este texto?",
            "8. ¿Cómo puede este versículo fortalecer nuestra fe?",
            "9. ¿Qué preguntas o dudas surgen al leer este pasaje?",
            "10. ¿Cómo podemos compartir esta verdad con otros?",
        ]

        return questions

    @staticmethod
    def suggest_illustrations(verse: BibleVerse) -> List[str]:
        """
        Sugiere ilustraciones para el sermón.

        Args:
            verse: Versículo base

        Returns:
            Lista de ideas para ilustraciones
        """
        illustrations = []
        text_lower = verse.text.lower()

        if any(word in text_lower for word in ["pastor", "oveja"]):
            illustrations.append(
                "ILUSTRACIÓN: El cuidado del pastor por sus ovejas - "
                "Relatar cómo un pastor conoce cada oveja por nombre y las protege"
            )

        if any(word in text_lower for word in ["luz", "lámpara"]):
            illustrations.append(
                "ILUSTRACIÓN: La luz en la oscuridad - "
                "Demostrar cómo una pequeña luz puede iluminar un cuarto oscuro"
            )

        if any(word in text_lower for word in ["fundamento", "roca", "cimiento"]):
            illustrations.append(
                "ILUSTRACIÓN: Construcción sobre roca vs. arena - "
                "Comparar dos casas construidas sobre diferentes fundamentos"
            )

        if any(word in text_lower for word in ["sembrar", "semilla", "fruto"]):
            illustrations.append(
                "ILUSTRACIÓN: El proceso de crecimiento de una semilla - "
                "Explicar cómo una semilla pequeña produce gran fruto"
            )

        if any(word in text_lower for word in ["amor", "amó"]):
            illustrations.append(
                "ILUSTRACIÓN: El amor sacrificial - "
                "Relatar una historia de amor incondicional (ej: parábola del hijo pródigo)"
            )

        # Ilustraciones generales
        illustrations.extend([
            "TESTIMONIO PERSONAL: Compartir una experiencia personal relacionada",
            "HISTORIA CONTEMPORÁNEA: Usar un ejemplo de la vida actual",
            "ANALOGÍA: Crear una comparación que clarifique el concepto",
            "OBJETO VISUAL: Usar un objeto físico para ilustrar el punto",
        ])

        return illustrations

    @staticmethod
    def create_teaching_plan(verse: BibleVerse) -> str:
        """
        Crea un plan completo de enseñanza.

        Args:
            verse: Versículo base

        Returns:
            Plan de enseñanza completo
        """
        plan = f"{'=' * 60}\n"
        plan += "PLAN DE ENSEÑANZA HOMILÉTICA\n"
        plan += f"{'=' * 60}\n\n"

        plan += f"Texto: {verse.get_reference()}\n"
        plan += f'"{verse.text}"\n\n'

        # Objetivos
        plan += "OBJETIVOS DE ENSEÑANZA:\n"
        plan += "1. CONOCIMIENTO: Que los oyentes comprendan el significado del texto\n"
        plan += "2. ACTITUD: Que los oyentes desarrollen una respuesta apropiada\n"
        plan += "3. ACCIÓN: Que los oyentes apliquen el texto en su vida\n\n"

        # Bosquejo
        plan += HomileticsTools.generate_sermon_outline(verse)
        plan += "\n"

        # Aplicaciones
        plan += f"\n{'=' * 60}\n"
        plan += "APLICACIONES PRÁCTICAS:\n"
        plan += f"{'=' * 60}\n"
        applications = HomileticsTools.suggest_applications(verse)
        for i, app in enumerate(applications, 1):
            plan += f"{i}. {app}\n"

        # Ilustraciones
        plan += f"\n{'=' * 60}\n"
        plan += "IDEAS PARA ILUSTRACIONES:\n"
        plan += f"{'=' * 60}\n"
        illustrations = HomileticsTools.suggest_illustrations(verse)
        for i, ill in enumerate(illustrations, 1):
            plan += f"{i}. {ill}\n"

        # Preguntas para discusión
        plan += f"\n{'=' * 60}\n"
        plan += "PREGUNTAS PARA DISCUSIÓN:\n"
        plan += f"{'=' * 60}\n"
        questions = HomileticsTools.generate_discussion_questions(verse)
        for question in questions:
            plan += f"{question}\n"

        # Recursos adicionales
        plan += f"\n{'=' * 60}\n"
        plan += "RECURSOS ADICIONALES SUGERIDOS:\n"
        plan += f"{'=' * 60}\n"
        plan += "• Comentarios bíblicos sobre " + verse.book + "\n"
        plan += "• Concordancia para estudiar palabras clave\n"
        plan += "• Referencias cruzadas relacionadas\n"
        plan += "• Contexto histórico y cultural del período\n"

        return plan
