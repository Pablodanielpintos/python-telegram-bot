"""Sistema de menús para la interfaz CLI."""

from typing import Callable, Dict, List, Optional


class Menu:
    """Clase para manejar menús interactivos."""

    def __init__(self, title: str):
        """
        Inicializa un menú.

        Args:
            title: Título del menú
        """
        self.title = title
        self.options: Dict[str, tuple[str, Callable]] = {}

    def add_option(self, key: str, description: str, action: Callable) -> None:
        """
        Agrega una opción al menú.

        Args:
            key: Tecla para seleccionar la opción
            description: Descripción de la opción
            action: Función a ejecutar cuando se selecciona
        """
        self.options[key] = (description, action)

    def display(self) -> None:
        """Muestra el menú en pantalla."""
        print("\n" + "=" * 60)
        print(f"{self.title:^60}")
        print("=" * 60)
        for key, (description, _) in self.options.items():
            print(f"  [{key}] {description}")
        print("=" * 60)

    def get_choice(self) -> Optional[str]:
        """
        Obtiene la elección del usuario.

        Returns:
            La opción seleccionada o None si es inválida
        """
        choice = input("\nSeleccione una opción: ").strip().lower()
        return choice if choice in self.options else None

    def execute(self, choice: str) -> bool:
        """
        Ejecuta la acción asociada a una opción.

        Args:
            choice: Opción seleccionada

        Returns:
            True si debe continuar, False si debe salir
        """
        if choice in self.options:
            _, action = self.options[choice]
            return action()
        return True

    def run(self) -> None:
        """Ejecuta el bucle principal del menú."""
        while True:
            self.display()
            choice = self.get_choice()

            if choice is None:
                print("\n❌ Opción inválida. Por favor, intente de nuevo.")
                input("\nPresione Enter para continuar...")
                continue

            should_continue = self.execute(choice)
            if not should_continue:
                break


class SubMenu(Menu):
    """Submenú que puede regresar al menú anterior."""

    def __init__(self, title: str):
        """
        Inicializa un submenú.

        Args:
            title: Título del submenú
        """
        super().__init__(title)
        self.add_option("0", "← Volver al menú anterior", lambda: False)
