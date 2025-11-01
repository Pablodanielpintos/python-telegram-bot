"""Léxico de palabras bíblicas en hebreo, arameo y griego."""

from typing import List, Optional
from ..models.translation import Translation

# Léxico de palabras bíblicas
LEXICON = [
    # Hebreo
    Translation(
        original_word="בְּרֵאשִׁית",
        language="hebreo",
        transliteration="bereshit",
        meaning="En el principio",
        strong_number="H7225",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Génesis 1:1 - En el principio creó Dios"],
    ),
    Translation(
        original_word="אֱלֹהִים",
        language="hebreo",
        transliteration="Elohim",
        meaning="Dios (plural de majestad)",
        strong_number="H430",
        grammatical_info="Sustantivo masculino plural",
        usage_examples=["Génesis 1:1 - creó Dios los cielos"],
    ),
    Translation(
        original_word="יְהוָה",
        language="hebreo",
        transliteration="YHWH / Yahweh / Jehová",
        meaning="El nombre propio de Dios, el Eterno",
        strong_number="H3068",
        grammatical_info="Nombre propio",
        usage_examples=["Salmos 23:1 - Jehová es mi pastor"],
    ),
    Translation(
        original_word="רָעָה",
        language="hebreo",
        transliteration="ra'ah",
        meaning="Pastor, apacentar, cuidar",
        strong_number="H7462",
        grammatical_info="Verbo",
        usage_examples=["Salmos 23:1 - Jehová es mi pastor"],
    ),
    Translation(
        original_word="אָהַב",
        language="hebreo",
        transliteration="ahav",
        meaning="Amar, amor",
        strong_number="H157",
        grammatical_info="Verbo",
        usage_examples=["Deuteronomio 6:5 - Amarás a Jehová tu Dios"],
    ),
    Translation(
        original_word="חֶסֶד",
        language="hebreo",
        transliteration="chesed",
        meaning="Misericordia, bondad, amor leal",
        strong_number="H2617",
        grammatical_info="Sustantivo masculino",
        usage_examples=["Salmos 136:1 - Porque para siempre es su misericordia"],
    ),
    Translation(
        original_word="שָׁלוֹם",
        language="hebreo",
        transliteration="shalom",
        meaning="Paz, bienestar, completitud",
        strong_number="H7965",
        grammatical_info="Sustantivo masculino",
        usage_examples=["Números 6:26 - y ponga en ti paz"],
    ),
    # Arameo
    Translation(
        original_word="מַלְכוּ",
        language="arameo",
        transliteration="malku",
        meaning="Reino",
        strong_number="H4437",
        grammatical_info="Sustantivo masculino",
        usage_examples=["Daniel 2:44 - el Dios del cielo levantará un reino"],
    ),
    Translation(
        original_word="אֱלָהּ",
        language="arameo",
        transliteration="elah",
        meaning="Dios",
        strong_number="H426",
        grammatical_info="Sustantivo masculino",
        usage_examples=["Daniel 2:28 - Pero hay un Dios en los cielos"],
    ),
    Translation(
        original_word="שְׁמַיָּא",
        language="arameo",
        transliteration="shemayya",
        meaning="Cielos",
        strong_number="H8065",
        grammatical_info="Sustantivo masculino plural",
        usage_examples=["Daniel 2:28 - hay un Dios en los cielos"],
    ),
    # Griego
    Translation(
        original_word="ἀγάπη",
        language="griego",
        transliteration="agape",
        meaning="Amor divino, amor incondicional",
        strong_number="G26",
        grammatical_info="Sustantivo femenino",
        usage_examples=["1 Corintios 13:4 - El amor es sufrido, es benigno"],
    ),
    Translation(
        original_word="πίστις",
        language="griego",
        transliteration="pistis",
        meaning="Fe, confianza, fidelidad",
        strong_number="G4102",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Hebreos 11:1 - Es, pues, la fe la certeza"],
    ),
    Translation(
        original_word="χάρις",
        language="griego",
        transliteration="charis",
        meaning="Gracia, favor divino",
        strong_number="G5485",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Efesios 2:8 - Porque por gracia sois salvos"],
    ),
    Translation(
        original_word="λόγος",
        language="griego",
        transliteration="logos",
        meaning="Palabra, verbo, razón, mensaje",
        strong_number="G3056",
        grammatical_info="Sustantivo masculino",
        usage_examples=["Juan 1:1 - En el principio era el Verbo"],
    ),
    Translation(
        original_word="ἐκκλησία",
        language="griego",
        transliteration="ekklesia",
        meaning="Iglesia, asamblea, congregación",
        strong_number="G1577",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Mateo 16:18 - edificaré mi iglesia"],
    ),
    Translation(
        original_word="εὐαγγέλιον",
        language="griego",
        transliteration="euangelion",
        meaning="Evangelio, buenas nuevas",
        strong_number="G2098",
        grammatical_info="Sustantivo neutro",
        usage_examples=["Marcos 1:15 - Creed en el evangelio"],
    ),
    Translation(
        original_word="δύναμις",
        language="griego",
        transliteration="dynamis",
        meaning="Poder, fuerza, milagro",
        strong_number="G1411",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Hechos 1:8 - recibiréis poder"],
    ),
    Translation(
        original_word="σωτηρία",
        language="griego",
        transliteration="soteria",
        meaning="Salvación, liberación",
        strong_number="G4991",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Efesios 2:8 - por gracia sois salvos"],
    ),
    Translation(
        original_word="ἁμαρτία",
        language="griego",
        transliteration="hamartia",
        meaning="Pecado, error, falta",
        strong_number="G266",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Romanos 3:23 - por cuanto todos pecaron"],
    ),
    Translation(
        original_word="βασιλεία",
        language="griego",
        transliteration="basileia",
        meaning="Reino, reinado, dominio",
        strong_number="G932",
        grammatical_info="Sustantivo femenino",
        usage_examples=["Mateo 6:33 - Buscad primeramente el reino de Dios"],
    ),
]


def get_all_translations() -> List[Translation]:
    """Retorna todas las traducciones disponibles en el léxico."""
    return LEXICON


def get_translation(word: str) -> Optional[Translation]:
    """
    Busca una traducción específica por palabra original o transliteración.

    Args:
        word: Palabra a buscar (original o transliteración)

    Returns:
        La traducción si se encuentra, None en caso contrario
    """
    word_lower = word.lower()
    for translation in LEXICON:
        if (
            word_lower in translation.original_word.lower()
            or word_lower in translation.transliteration.lower()
        ):
            return translation
    return None


def search_lexicon(query: str) -> List[Translation]:
    """
    Busca en el léxico por palabra, significado o transliteración.

    Args:
        query: Texto a buscar

    Returns:
        Lista de traducciones que coinciden con la búsqueda
    """
    query_lower = query.lower()
    results = []
    for translation in LEXICON:
        if (
            query_lower in translation.original_word.lower()
            or query_lower in translation.transliteration.lower()
            or query_lower in translation.meaning.lower()
        ):
            results.append(translation)
    return results


def get_translations_by_language(language: str) -> List[Translation]:
    """
    Obtiene todas las traducciones de un idioma específico.

    Args:
        language: Idioma (hebreo, arameo, griego)

    Returns:
        Lista de traducciones del idioma especificado
    """
    return [
        translation
        for translation in LEXICON
        if translation.language.lower() == language.lower()
    ]


def get_translation_by_strong(strong_number: str) -> Optional[Translation]:
    """
    Busca una traducción por su número Strong.

    Args:
        strong_number: Número Strong (ej: H7225, G26)

    Returns:
        La traducción si se encuentra, None en caso contrario
    """
    for translation in LEXICON:
        if translation.strong_number and translation.strong_number == strong_number:
            return translation
    return None
