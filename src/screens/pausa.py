
from pathlib import Path

import pygame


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

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
