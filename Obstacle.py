import os
import pygame
from Const import ASSETS_DIR, WIN_HEIGHT, OBSTACLE_SPEED


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, name, x_pos):

        super().__init__()
        path = os.path.join(ASSETS_DIR, name + ".png")
        self.image = pygame.image.load(path).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.bottom = WIN_HEIGHT - 40
        self.rect.x = x_pos
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = OBSTACLE_SPEED

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()
