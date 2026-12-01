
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
        button_y = 460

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
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            for button_name, rect in self.button_rects.items():
                if rect.collidepoint(event.pos):
                    return button_name

        return None            


    def draw(self, screen):
        if self.frame:
            screen.blit(self.frame, (0, 0))

        for button_name, position in self.button_positions.items():
            state = self.button_states[button_name]
            button = self.buttons[button_name][state]

            screen.blit(button, position)
