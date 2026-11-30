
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

    def draw(self, screen):
        if self.frame:
            screen.blit(self.frame, (0, 0))
