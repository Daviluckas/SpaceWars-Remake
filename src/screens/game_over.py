
from pathlib import Path

import cv2
import pygame


ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"


class GameOver:
    def __init__(self):
        video_path = (
            ASSETS_DIR / "sprites" / "game-over" / "background.mp4"
        )

        self.video = cv2.VideoCapture(str(video_path))
        self.frame = None

        self.read_frame()

        self.buttons = {}

        buttons_dir = (
            ASSETS_DIR / "sprites" / "game-over" / "buttons"
        )

        for button_name in ("jogar_novamente", "menu_principal"):
            self.buttons[button_name] = {}

            for state in ("normal", "hover", "press"):
                image = pygame.image.load(
                    buttons_dir / f"{button_name}_{state}.png"
                ).convert_alpha()

                image = pygame.transform.smoothscale(
                    image,
                    (
                        int(image.get_width() * 0.7),
                        int(image.get_height() * 0.7)
                    )
                )

                self.buttons[button_name][state] = image

        self.button_positions = {}

        gap = 20

        jogar = self.buttons["jogar_novamente"]["normal"]
        menu = self.buttons["menu_principal"]["normal"]

        total_width = jogar.get_width() + gap + menu.get_width()

        start_x = (800 - total_width) // 2
        button_height = max(
            jogar.get_height(),
            menu.get_height()
        )

        button_y = 600 - button_height - 45

        self.button_positions["jogar_novamente"] = (
            start_x,
            button_y
        )

        self.button_positions["menu_principal"] = (
            start_x + jogar.get_width() + gap,
            button_y
        )

        self.button_rects = {}

        for button_name, position in self.button_positions.items():
            image = self.buttons[button_name]["normal"]

            self.button_rects[button_name] = image.get_rect(
                topleft=position
            )

        self.button_states = {
            "jogar_novamente": "normal",
            "menu_principal": "normal"
        }


        self.player_name = ""
        self.name_confirmed = False

        self.name_font = pygame.font.Font(
            ASSETS_DIR / "fonts" / "PressStart2P-Regular.ttf",
            14
        )

        self.name_rect = pygame.Rect(250, 420, 300, 40)

    def read_frame(self):
        success, frame = self.video.read()

        if not success:
            self.video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            success, frame = self.video.read()

        if success:
            frame = cv2.resize(frame, (800, 600))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            self.frame = pygame.surfarray.make_surface(
                frame.swapaxes(0, 1)
            )

    
    def update(self, dt):
        self.read_frame()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()[0]

        for button_name, rect in self.button_rects.items():
            if rect.collidepoint(mouse_pos):
                if mouse_pressed:
                    self.button_states[button_name] = "press"
                else:
                    self.button_states[button_name] = "hover"
            else:
                self.button_states[button_name] = "normal"


    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and not self.name_confirmed:
            if event.key == pygame.K_BACKSPACE:
                self.player_name = self.player_name[:-1]

            elif event.key == pygame.K_RETURN:
                if self.player_name.strip():
                    self.name_confirmed = True

            elif event.unicode.isprintable() and len(self.player_name) < 12:
                if event.unicode.isalnum() or event.unicode == " ":
                    self.player_name += event.unicode

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            for button_name, rect in self.button_rects.items():
                if rect.collidepoint(event.pos):
                    return button_name

        return None


    def draw(self, screen):
        if self.frame:
            screen.blit(self.frame, (0, 0))

        name_label = (
            "NOME CONFIRMADO!"
            if self.name_confirmed
            else "DIGITE SEU NOME:"
        )

        name_text = self.name_font.render(
            name_label,
            True,
            (255, 255, 255)
        )

        name_rect = name_text.get_rect(center=(400, 390))
        screen.blit(name_text, name_rect)

        pygame.draw.rect(
            screen,
            (12, 16, 45),
            self.name_rect,
            border_radius=5
        )

        pygame.draw.rect(
            screen,
            (220, 45, 45),
            self.name_rect,
            2,
            border_radius=5
        )

        display_name = self.player_name

        if (
            not self.name_confirmed
            and (pygame.time.get_ticks() // 500) % 2 == 0
        ):
            display_name += "|"

        player_name = self.name_font.render(
            display_name,
            True,
            (255, 255, 255)
        )

        player_name_rect = player_name.get_rect(
            center=self.name_rect.center
        )

        screen.blit(player_name, player_name_rect)

        for button_name, position in self.button_positions.items():
            state = self.button_states[button_name]
            button = self.buttons[button_name][state]

            screen.blit(button, position)
