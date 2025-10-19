import pygame
from pygame.locals import QUIT
from sys import exit
from Const import WIN_WIDTH, WIN_HEIGHT
from Game import Game


def main():
    pygame.init()
    window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    pygame.mixer.music.load('./assets/BGM.mp3')
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.1)
    pygame.display.set_caption("Wild Runner")

    game = Game(window)
    clock = pygame.time.Clock()

    while game.is_running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == QUIT:
                game.is_running = False
            game.handle_event(event)

        game.update()
        game.draw(window)

        pygame.display.flip()

    pygame.quit()
    exit()


if __name__ == "__main__":
    main()
