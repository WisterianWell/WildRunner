import os
import pygame
from Const import ASSETS_DIR, BACKGROUND_SPEED, WIN_WIDTH


class Background:
    def __init__(self, layer_names):
        self.layers = []
        for name in layer_names:
            path = os.path.join(ASSETS_DIR, f"{name}.png")
            surf = pygame.image.load(path).convert_alpha()

            rect1 = surf.get_rect(topleft=(0, 0))
            rect2 = surf.get_rect(topleft=(WIN_WIDTH, 0))
            speed = BACKGROUND_SPEED.get(name, 0)

            self.layers.append({
                'name': name,
                'surf': surf,
                'rects': [rect1, rect2],
                'speed': speed
            })

    def update(self):
        for layer in self.layers:
            for rect in layer['rects']:
                rect.x -= layer['speed']
                if rect.right <= 0:
                    rect.x = rect.width - 1

    def draw(self, window: pygame.Surface):
        for layer in self.layers:
            for rect in layer['rects']:
                window.blit(layer['surf'], rect)
