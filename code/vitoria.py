import pygame

from pygame import Surface, Rect
from pygame.font import Font

from code.const import COLOR_ORANGE, WIN_WIDTH, WIN_HEIGHT, COLOR_BLACK


class Vitoria1:
    def __init__(self, window: Surface, message: str):
        self.window = window
        self.surf = pygame.image.load("./asset/MenuBg.png").convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):
        menu_option = 0
        pygame.mixer_music.load("./asset/Menu.mp3")
        pygame.mixer_music.play(-1)

        while True:
            pygame.display.flip()
            self.window.fill(COLOR_BLACK)
            self.window.blit(source=self.surf, dest=self.rect)
            self.vitoria_text(text_size=48, text="PLAYER 1 WIN", text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, 50))
            self.vitoria_text(text_size=30, text="Press ESC to return to menu", text_color=COLOR_ORANGE, text_pos=(
                WIN_WIDTH / 4, WIN_HEIGHT - 30))
            pass

            for event in pygame.event.get():
                self.vitoria_text(text_size=15, text="Press ESC to return",
                                  text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, WIN_HEIGHT - 20))
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return

    def vitoria_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple, ):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter0", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_react: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_react)


class Vitoria2:
    def __init__(self, window: Surface, message: str):
        self.window = window
        self.surf = pygame.image.load("./asset/MenuBg.png").convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):
        menu_option = 0
        pygame.mixer_music.load("./asset/Menu.mp3")
        pygame.mixer_music.play(-1)

        while True:
            pygame.display.flip()
            self.window.fill(COLOR_BLACK)
            self.window.blit(source=self.surf, dest=self.rect)
            self.vitoria_text(text_size=48, text="PLAYER 2 WIN", text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, 50))
            self.vitoria_text(text_size=30, text="Press ESC to return to menu", text_color=COLOR_ORANGE, text_pos=(
                WIN_WIDTH / 4, WIN_HEIGHT - 30))
            pass

            for event in pygame.event.get():
                self.vitoria_text(text_size=15, text="Press ESC to return",
                                  text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, WIN_HEIGHT - 20))
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return

    def vitoria_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple, ):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter0", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_react: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_react)


class Empate:
    def __init__(self, window: Surface, message: str):
        self.window = window
        self.surf = pygame.image.load("./asset/MenuBg.png").convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):
        menu_option = 0
        pygame.mixer_music.load("./asset/Menu.mp3")
        pygame.mixer_music.play(-1)

        while True:
            pygame.display.flip()
            self.window.fill(COLOR_BLACK)
            self.window.blit(source=self.surf, dest=self.rect)
            self.vitoria_text(text_size=48, text="Empate", text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, 50))
            self.vitoria_text(text_size=30, text="Press ESC to return to menu", text_color=COLOR_ORANGE, text_pos=(
                WIN_WIDTH / 4, WIN_HEIGHT - 30))
            pass

            for event in pygame.event.get():
                self.vitoria_text(text_size=15, text="Press ESC to return",
                                  text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, WIN_HEIGHT - 20))
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return

    def vitoria_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple, ):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter0", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_react: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_react)
