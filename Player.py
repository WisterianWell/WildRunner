import os
import pygame
from Const import ASSETS_DIR, PLAYER_GRAVITY, PLAYER_JUMP_FORCE, WIN_HEIGHT


class Player(pygame.sprite.Sprite):
    def __init__(self, pos=(100, 200), scale=2):
        super().__init__()
        path = os.path.join(ASSETS_DIR, "PlayerRun.png")
        sprite_sheet = pygame.image.load(path).convert_alpha()

        self.player_sprites = []
        frame_w, frame_h = 32, 32
        for i in range(6):
            img = sprite_sheet.subsurface((i * frame_w, 0), (frame_w, frame_h))
            img = pygame.transform.scale(img, (frame_w * scale, frame_h * scale))
            self.player_sprites.append(img)

        self.index = 0.0
        self.image = self.player_sprites[0]
        self.rect = self.image.get_rect()
        self.rect.topleft = pos

        self.mask = pygame.mask.from_surface(self.image)

        self.y_vel = 0
        self.y_ground = WIN_HEIGHT - 40
        self.rect.bottom = self.y_ground
        self.on_ground = True
        self.anim_speed = 0.25

    def jump(self):
        if self.on_ground:
            self.y_vel = PLAYER_JUMP_FORCE
            self.on_ground = False

    def update(self):
        self.y_vel += PLAYER_GRAVITY
        self.rect.y += self.y_vel

        if self.rect.bottom >= self.y_ground:
            self.rect.bottom = self.y_ground
            self.y_vel = 0
            self.on_ground = True

        if not self.on_ground:
            self.image = self.player_sprites[0]
            self.mask = pygame.mask.from_surface(self.image)
        else:
            self.index += self.anim_speed
            if self.index >= len(self.player_sprites):
                self.index = 0
            self.image = self.player_sprites[int(self.index)]
            self.mask = pygame.mask.from_surface(self.image)
