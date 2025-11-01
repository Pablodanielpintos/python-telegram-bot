"""Base de datos de versículos bíblicos con ejemplos representativos."""

from typing import List, Optional
from ..models.bible_text import BibleVerse

# Base de datos de versículos bíblicos (ejemplos representativos)
BIBLE_VERSES = [
    # Antiguo Testamento - Hebreo
    BibleVerse(
        book="Génesis",
        chapter=1,
        verse=1,
        text="En el principio creó Dios los cielos y la tierra.",
        testament="Antiguo",
        original_language="hebreo",
    ),
    BibleVerse(
        book="Salmos",
        chapter=23,
        verse=1,
        text="Jehová es mi pastor; nada me faltará.",
        testament="Antiguo",
        original_language="hebreo",
    ),
    BibleVerse(
        book="Proverbios",
        chapter=3,
        verse=5,
        text="Fíate de Jehová de todo tu corazón, y no te apoyes en tu propia prudencia.",
        testament="Antiguo",
        original_language="hebreo",
    ),
    BibleVerse(
        book="Isaías",
        chapter=40,
        verse=31,
        text="Pero los que esperan a Jehová tendrán nuevas fuerzas; levantarán alas como las águilas.",
        testament="Antiguo",
        original_language="hebreo",
    ),
    BibleVerse(
        book="Jeremías",
        chapter=29,
        verse=11,
        text="Porque yo sé los pensamientos que tengo acerca de vosotros, dice Jehová, pensamientos de paz.",
        testament="Antiguo",
        original_language="hebreo",
    ),
    # Antiguo Testamento - Arameo
    BibleVerse(
        book="Daniel",
        chapter=2,
        verse=44,
        text="Y en los días de estos reyes el Dios del cielo levantará un reino que no será jamás destruido.",
        testament="Antiguo",
        original_language="arameo",
    ),
    BibleVerse(
        book="Esdras",
        chapter=6,
        verse=12,
        text="Y el Dios que hizo habitar allí su nombre destruya a todo rey y pueblo que pusiere su mano.",
        testament="Antiguo",
        original_language="arameo",
    ),
    # Nuevo Testamento - Griego
    BibleVerse(
        book="Juan",
        chapter=3,
        verse=16,
        text="Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="Mateo",
        chapter=28,
        verse=19,
        text="Por tanto, id, y haced discípulos a todas las naciones, bautizándolos en el nombre del Padre.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="Romanos",
        chapter=8,
        verse=28,
        text="Y sabemos que a los que aman a Dios, todas las cosas les ayudan a bien.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="Filipenses",
        chapter=4,
        verse=13,
        text="Todo lo puedo en Cristo que me fortalece.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="1 Corintios",
        chapter=13,
        verse=4,
        text="El amor es sufrido, es benigno; el amor no tiene envidia, el amor no es jactancioso.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="Efesios",
        chapter=2,
        verse=8,
        text="Porque por gracia sois salvos por medio de la fe; y esto no de vosotros, pues es don de Dios.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="Hebreos",
        chapter=11,
        verse=1,
        text="Es, pues, la fe la certeza de lo que se espera, la convicción de lo que no se ve.",
        testament="Nuevo",
        original_language="griego",
    ),
    BibleVerse(
        book="Santiago",
        chapter=1,
        verse=5,
        text="Y si alguno de vosotros tiene falta de sabiduría, pídala a Dios, el cual da a todos abundantemente.",
        testament="Nuevo",
        original_language="griego",
    ),
]


def get_all_verses() -> List[BibleVerse]:
    """Retorna todos los versículos disponibles."""
    return BIBLE_VERSES


def search_verse(query: str) -> List[BibleVerse]:
    """
    Busca versículos que contengan el texto especificado.

    Args:
        query: Texto a buscar en los versículos

    Returns:
        Lista de versículos que coinciden con la búsqueda
    """
    query_lower = query.lower()
    return [
        verse
        for verse in BIBLE_VERSES
        if query_lower in verse.text.lower()
        or query_lower in verse.book.lower()
    ]


def get_verse_by_reference(book: str, chapter: int, verse: int) -> Optional[BibleVerse]:
    """
    Obtiene un versículo específico por su referencia.

    Args:
        book: Nombre del libro
        chapter: Número del capítulo
        verse: Número del versículo

    Returns:
        El versículo si se encuentra, None en caso contrario
    """
    for bible_verse in BIBLE_VERSES:
        if (
            bible_verse.book.lower() == book.lower()
            and bible_verse.chapter == chapter
            and bible_verse.verse == verse
        ):
            return bible_verse
    return None


def get_verses_by_language(language: str) -> List[BibleVerse]:
    """
    Obtiene todos los versículos en un idioma original específico.

    Args:
        language: Idioma original (hebreo, arameo, griego)

    Returns:
        Lista de versículos en el idioma especificado
    """
    return [
        verse
        for verse in BIBLE_VERSES
        if verse.original_language.lower() == language.lower()
    ]


def get_verses_by_testament(testament: str) -> List[BibleVerse]:
    """
    Obtiene todos los versículos de un testamento específico.

    Args:
        testament: Testamento (Antiguo o Nuevo)

    Returns:
        Lista de versículos del testamento especificado
    """
    return [
        verse for verse in BIBLE_VERSES if verse.testament.lower() == testament.lower()
    ]
