
from pathlib import Path

import pygame

from src.systems.menu_button import MenuButton


ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"


class SobreScreen:
    def __init__(self):
        self.background = pygame.image.load(
            ASSETS_DIR / "sprites" / "sobre" / "bg_sobre.jpg"
        ).convert()

        self.background = pygame.transform.scale(
            self.background,
            (800, 600)
        )

        buttons_path = ASSETS_DIR / "sprites" / "sobre" / "buttons"

        voltar_normal = pygame.image.load(
            buttons_path / "voltar_normal.png"
        ).convert_alpha()

        voltar_hover = pygame.image.load(
            buttons_path / "voltar_hover.png"
        ).convert_alpha()

        voltar_press = pygame.image.load(
            buttons_path / "voltar_press.png"
        ).convert_alpha()

        button_width = 140
        button_height = int(
            voltar_normal.get_height()
            * button_width / voltar_normal.get_width()
        )

        button_size = (button_width, button_height)

        voltar_normal = pygame.transform.smoothscale(
            voltar_normal, button_size
        )

        voltar_hover = pygame.transform.smoothscale(
            voltar_hover, button_size
        )

        voltar_press = pygame.transform.smoothscale(
            voltar_press, button_size
        )

        button_x = (800 - button_width) // 2
        button_y = 600 - button_height - 35

        self.button_voltar = MenuButton(
            voltar_normal,
            voltar_hover,
            voltar_press,
            button_x,
            button_y
        )

    def update(self):
        self.button_voltar.update()

    def handle_event(self, event):
        return self.button_voltar.handle_event(event)

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        self.button_voltar.draw(screen)
