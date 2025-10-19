import os

C_BLACK = (0, 0, 0)

WIN_WIDTH = 576
WIN_HEIGHT = 324

BASE_DIR = os.path.dirname(__file__)
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

MENU_OPTION = ('START',
               'EXIT')

BACKGROUND_SPEED = {
    'LevelBg0': 1,
    'LevelBg1': 2,
    'LevelBg2': 4,
    'LevelBg3': 3,
}

OBSTACLE_SPEED = 4

OBSTACLE_INTERVAL = 2000

PLAYER_JUMP_FORCE = -15

PLAYER_GRAVITY = 0.8
