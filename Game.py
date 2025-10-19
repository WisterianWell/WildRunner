import pygame
import random

from pygame import Surface, Rect
from pygame.font import Font

from Player import Player
from Background import Background
from Obstacle import Obstacle
from Const import WIN_WIDTH, WIN_HEIGHT, C_BLACK, OBSTACLE_INTERVAL


class Game:
    def __init__(self, window):
        self.window = window
        self.background = Background([
            "LevelBg0",
            "LevelBg1",
            "LevelBg2",
            "LevelBg3"
        ])

        self.sprites = pygame.sprite.Group()
        self.player = Player()
        self.sprites.add(self.player)

        self.obstacles = pygame.sprite.Group()
        self.obstacle_timer = 0
        self.obstacle_interval = OBSTACLE_INTERVAL

        self.score = 0

        self.is_running = True
        self.game_over = False
        self.clock = pygame.time.Clock()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not self.game_over:
                    self.player.jump()
                    jump_sound = pygame.mixer.Sound("./assets/Jump.mp3")
                    jump_sound.set_volume(0.2)
                    jump_sound.play()
                else:
                    self.restart_game()

    def restart_game(self):
        self.obstacles.empty()
        self.sprites.empty()
        self.player = Player()
        self.sprites.add(self.player)
        self.score = 0
        self.obstacle_timer = 0
        self.game_over = False
        self.is_running = True

    def spawn_obstacle(self):
        cactus_types = ["Tree", "Rock1", "Rock2"]
        name = random.choice(cactus_types)
        obstacle = Obstacle(name, WIN_WIDTH + 50)
        self.obstacles.add(obstacle)
        self.sprites.add(obstacle)

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name='Lucida Sans Typewriter', size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(text_surf, text_rect)

    def update(self):
        if self.game_over:
            return

        dt = self.clock.tick()
        self.background.update()
        self.sprites.update()
        self.obstacle_timer += dt
        self.score += 1

        if self.obstacle_timer >= self.obstacle_interval:
            self.spawn_obstacle()
            self.obstacle_timer = 0

        if pygame.sprite.spritecollide(self.player, self.obstacles, False, pygame.sprite.collide_mask):
            self.game_over = True

    def draw(self, window):
        self.background.draw(window)
        self.sprites.draw(window)

        self.menu_text(20, f"Score: {self.score}", C_BLACK, (100, 20))

        if self.game_over:
            self.menu_text(20, "GAME OVER!", C_BLACK, ((WIN_WIDTH / 2), 70))
            self.menu_text(20, "Press SPACE to restart", C_BLACK, ((WIN_WIDTH / 2), 120))
