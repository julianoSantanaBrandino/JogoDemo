#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame.image
from pygame import Surface, Rect
from pygame.font import Font

from code.const import WIN_WIDTH, COLOR_ORANGE, MENU_OPTION, COLOR_WHITE, COLOR_YELLOW, COLOR_BLACK


class Menu:
    def __init__(self, window):
        self.window = window
        # Adicionando imagem com o caminho da pasta
        self.surf = pygame.image.load("./asset/MenuBg.png").convert_alpha()
        # Direcionando o ponto de iniio e fm do retangulo(rect)
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        # Importando musica
        pygame.mixer_music.load("./asset/Menu.mp3")
        # Reproduzir musica (-1 reproduz indefinidamente)
        pygame.mixer_music.play(-1)

        while True:
            # Esta dizendo que a imagem vem do surf e o destino é o rect
            self.window.blit(source=self.surf, dest=self.rect)
            # Fazendo o menu
            self.menu_text(text_size=50, text="Dragon", text_color=COLOR_ORANGE,
                           text_center_pos=((WIN_WIDTH / 2), 70))
            self.menu_text(text_size=50, text="Fly", text_color=COLOR_ORANGE,
                           text_center_pos=((WIN_WIDTH / 2), 120))
            self.menu_text(text_size=10, text="juliano Santana", text_color=COLOR_BLACK,
                           text_center_pos=(500, 20))
            self.menu_text(text_size=10, text="RU:4181224", text_color=COLOR_BLACK,
                           text_center_pos=(500, 30))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(text_size=20, text=MENU_OPTION[i], text_color=COLOR_YELLOW,
                                   text_center_pos=((WIN_WIDTH / 2), 200 + 20 * i))
                else:
                    self.menu_text(text_size=20, text=MENU_OPTION[i], text_color=COLOR_BLACK,
                                   text_center_pos=((WIN_WIDTH / 2), 200 + 20 * i))

            # Carregando imagem no Rect
            pygame.display.flip()

            # Check para todos os evento
            for event in pygame.event.get():
                # evento de fechar janela clicando no "x"
                if event.type == pygame.QUIT:
                    pygame.quit()  # Fechar janela
                    quit()  # End pygame

                # if movimentar o menu com seta para baixo
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option += 1
                        else:
                            menu_option = 0
                    # if movimentar o menu com seta para cima
                    if event.key == pygame.K_UP:
                        if menu_option > 0:
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTION) - 1
                    # Evento tecla enter
                    if event.key == pygame.K_RETURN:
                        return MENU_OPTION[menu_option]

    # Função de fontes para o menu

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple, antialias: bool = True):
        # Criando a fonte
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)

        # **CORREÇÃO CRÍTICA:**
        # 1. Removi o parâmetro `antialias=None` da definição, definindo o valor default como `True` no lugar.
        # 2. Corrigi `convert_apha()` para `convert_alpha()`.
        # 3. Usei `antialias` diretamente no argumento do método `render`.
        text_surf: Surface = text_font.render(text, antialias, text_color).convert_alpha()

        # Obtendo e centralizando o retângulo do texto
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)

        # Desenhando na janela
        self.window.blit(source=text_surf, dest=text_rect)
