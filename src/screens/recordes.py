
from pathlib import Path

import pygame

from src.systems.menu_button import MenuButton
from src.systems.records_manager import RecordsManager

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"


class RecordsScreen:
    def __init__(self):
        self.records_manager = RecordsManager()
        self.records = self.records_manager.load_records()
        self.background = pygame.image.load(
            ASSETS_DIR / "sprites" / "recordes" / "bg_recordes.png"
        ).convert()

        self.background = pygame.transform.scale(
            self.background,
            (800, 600)
        )

        self.title_font = pygame.font.Font(
            ASSETS_DIR / "fonts" / "PressStart2P-Regular.ttf", 24
        )

        self.header_font = pygame.font.Font(
            ASSETS_DIR / "fonts" / "PressStart2P-Regular.ttf", 10
        )

        buttons_path = ASSETS_DIR / "sprites" / "sobre" / "buttons"

        normal = pygame.image.load(
            buttons_path / "voltar_normal.png"
        ).convert_alpha()

        hover = pygame.image.load(
            buttons_path / "voltar_hover.png"
        ).convert_alpha()

        press = pygame.image.load(
            buttons_path / "voltar_press.png"
        ).convert_alpha()

        button_width = 120
        button_height = int(
            normal.get_height() * button_width / normal.get_width()
        )

        button_size = (button_width, button_height)

        normal = pygame.transform.smoothscale(normal, button_size)
        hover = pygame.transform.smoothscale(hover, button_size)
        press = pygame.transform.smoothscale(press, button_size)

        button_x = (800 - button_width) // 2
        button_y = 600 - button_height - 10

        self.back_button = MenuButton(
            normal,
            hover,
            press,
            button_x,
            button_y
        )

    def update(self):
        self.back_button.update()

    def handle_event(self, event):
        return self.back_button.handle_event(event)

    def draw_ranking(self, screen):
      start_y = 145
      row_height = 34
      spacing = 6

    def draw_ranking(self, screen):
      start_y = 145
      row_height = 34
      spacing = 6

      for i in range(len(self.records)):
          y = start_y + i * (row_height + spacing)

          pygame.draw.rect(
              screen,
              (12, 16, 45),
              (145, y, 510, row_height),
              border_radius=5
          )

          record = self.records[i]

          position = self.header_font.render(
              str(i + 1), True, (255, 255, 255)
          )

          name = self.header_font.render(
              record["name"], True, (255, 255, 255)
          )

          score = self.header_font.render(
              str(record["score"]), True, (255, 255, 255)
          )

          screen.blit(
              position,
              position.get_rect(center=(175, y + row_height // 2))
          )

          screen.blit(
              name,
              name.get_rect(center=(350, y + row_height // 2))
          )

          screen.blit(
              score,
              score.get_rect(center=(575, y + row_height // 2))
          )

    def draw(self, screen):
        screen.blit(self.background, (0, 0))

        title = self.title_font.render(
            "RECORDES", True, (255, 255, 255)
        )

        title_rect = title.get_rect(center=(400, 75))
        screen.blit(title, title_rect)

        self.draw_ranking(screen)

        headers = [
            ("POS.", 175),
            ("JOGADOR", 350),
            ("PONTOS", 575)
        ]

        for text, x in headers:
            header = self.header_font.render(
                text, True, (120, 210, 255)
            )

            header_rect = header.get_rect(center=(x, 125))
            screen.blit(header, header_rect)

        self.back_button.draw(screen)
