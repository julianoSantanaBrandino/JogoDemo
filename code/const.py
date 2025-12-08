# C
from typing import Tuple

import pygame

COLOR_ORANGE = (255, 128, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_YELLOW = (255, 255, 0)
COLOR_WHIT = (255, 255, 255)
COLOR_GREEN = (0, 128, 0)
COLOR_CYAN = (0, 128, 128)
COLOR_BLACK = (0, 0, 0)
COLOR_BLUE = (0, 0, 255)
COLOR_RED = (255, 0, 0)
# c
CONTROL = {
    "Comandos player 1"
    "Atirar - Barra de espaço"
    "Mover para cima - Seta para cima"
    "Mover para Baixo - Seta para baixo"
    "Mover para direita - Seta para direita"
    "Mover para esquerda - Seta para esquerda"

    "Comandos player 2"
    "Atirar - Tecla Contron"
    "Mover para cima - Tecla W"
    "Mover para Baixo - Tecla S"
    "Mover para direita - Tecla D"
    "Mover para esquerda - Tecla A"

}
# E
EVENT_ENEMY = pygame.USEREVENT + 1
EVENT_TIMEOUT = pygame.USEREVENT + 2
ENTITY_SPEED = {
    "Level1Bg0": 1,
    "Level1Bg1": 2,
    "Level1Bg2": 3,
    "Level1Bg3": 4,
    "Level1Bg4": 5,
    "Level2Bg0": 0,
    "Level2Bg1": 1,
    "Level2Bg2": 2,
    "Level2Bg3": 2,
    "Level2Bg4": 2,
    "Player1": 3,
    "Player2": 3,
    "Enemy1": 7,
    "Enemy2": 6,
    "Player1shoot": 5,
    "Player2shoot": 5,

}
ENTITY_DAMAGE = {
    "Level1Bg0": 0,
    "Level1Bg1": 0,
    "Level1Bg2": 0,
    "Level1Bg3": 0,
    "Level1Bg4": 0,
    "Level2Bg0": 0,
    "Level2Bg1": 0,
    "Level2Bg2": 0,
    "Level2Bg3": 0,
    "Level2Bg4": 0,
    "Player1": 1,
    "Player2": 1,
    "Player1shoot": 10,
    "Player2shoot": 20,
    "Enemy1": 15,
    "Enemy2": 20,

}
ENTITY_SCORE = {
    "Level1Bg0": 0,
    "Level1Bg1": 0,
    "Level1Bg2": 0,
    "Level1Bg3": 0,
    "Level1Bg4": 0,
    "Level2Bg0": 0,
    "Level2Bg1": 0,
    "Level2Bg2": 0,
    "Level2Bg3": 0,
    "Level2Bg4": 0,
    "Player1": 0,
    "Player2": 0,
    "Player1shoot": 0,
    "Player2shoot": 0,
    "Enemy1": 100,
    "Enemy2": 125,

}

ENTITY_HEALTH = {
    "Level1Bg0": 999,
    "Level1Bg1": 999,
    "Level1Bg2": 999,
    "Level1Bg3": 999,
    "Level1Bg4": 999,
    "Level2Bg0": 999,
    "Level2Bg1": 999,
    "Level2Bg2": 999,
    "Level2Bg3": 999,
    "Level2Bg4": 999,
    "Player1": 300,
    "Player1shoot": 1,
    "Player2": 300,
    "Player2shoot": 1,
    "Enemy1": 50,
    "Enemy2": 60,

}
ENTITY_SHOOT_DELAY = {
    "Player1": 15,
    "Player2": 15,
    "Enemy1": 50,
    "Enemy2": 50,
}
# M
MENU_OPTION = ("NEW GAME 1P",
               "NEW GAME 2P - COOPERATIVE",
               "NEW GAME 2P - COMPETITIVE",
               "SCORE",
               "CONTROLS",
               "EXIT"
               )

# P
PLAYER_KEY_UP = {"Player1": pygame.K_UP,
                 "Player2": pygame.K_w}

PLAYER_KEY_DOWN = {"Player1": pygame.K_DOWN,
                   "Player2": pygame.K_s}

PLAYER_KEY_LEFT = {"Player1": pygame.K_LEFT,
                   "Player2": pygame.K_a}

PLAYER_KEY_RIGHT = {"Player1": pygame.K_RIGHT,
                    "Player2": pygame.K_d}

PLAYER_KEY_SHOOT = {"Player1": pygame.K_SPACE,
                    "Player2": pygame.K_LCTRL}
# t
TIMEOUT_STEP = 100
TIMEOUT_LEVEL = 40000

# s
SPAWN_TIME = 400

# w
WIN_WIDTH = 576
WIN_HEIGHT = 324

# s
SCORE_POS = {"Title": (WIN_WIDTH / 3, 50),
              "EnterName": (WIN_WIDTH / 3, 80),
              "Label": (WIN_WIDTH / 3, 90),
              "Name": (WIN_WIDTH / 3, 110),
              0: (WIN_WIDTH / 3, 110),
              1: (WIN_WIDTH / 3, 130),
              2: (WIN_WIDTH / 3, 150),
              3: (WIN_WIDTH / 3, 170),
              4: (WIN_WIDTH / 3, 190),
              5: (WIN_WIDTH / 3, 210),
              6: (WIN_WIDTH / 3, 230),
              7: (WIN_WIDTH / 3, 250),
              8: (WIN_WIDTH / 3, 270),
              9: (WIN_WIDTH / 3, 290),
              }
