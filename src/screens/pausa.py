
from pathlib import Path

import pygame

from src.systems.menu_button import MenuButton


ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"


class PauseScreen:
    def __init__(self):
        self.background = pygame.image.load(
            ASSETS_DIR / "sprites" / "pausa" / "bg_pausa.png"
        ).convert()

        self.background = pygame.transform.scale(
            self.background,
            (800, 600)
        )

        buttons_path = ASSETS_DIR / "sprites" / "pausa" / "buttons"

        button_width = 260

        button_names = {
            "continuar": "continuar",
            "reiniciar": "reiniciar",
            "menu_principal": "menu_principal"
        }

        self.buttons = {}

        for index, (action, name) in enumerate(button_names.items()):
            normal = pygame.image.load(
                buttons_path / f"{name}_normal.png"
            ).convert_alpha()

            hover = pygame.image.load(
                buttons_path / f"{name}_hover.png"
            ).convert_alpha()

            press = pygame.image.load(
                buttons_path / f"{name}_press.png"
            ).convert_alpha()

            button_height = int(
                normal.get_height()
                * button_width / normal.get_width()
            )

            button_size = (button_width, button_height)

            normal = pygame.transform.smoothscale(
                normal, button_size
            )

            hover = pygame.transform.smoothscale(
                hover, button_size
            )

            press = pygame.transform.smoothscale(
                press, button_size
            )

            button_x = (800 - button_width) // 2
            button_y = 260 + index * (button_height + 10)

            self.buttons[action] = MenuButton(
                normal,
                hover,
                press,
                button_x,
                button_y
            )

    def update(self):
        for button in self.buttons.values():
            button.update()

    def handle_event(self, event):
        for action, button in self.buttons.items():
            if button.handle_event(event):
                return action

        return None

    def draw(self, screen):
        screen.blit(self.background, (0, 0))

        for button in self.buttons.values():
            button.draw(screen)
