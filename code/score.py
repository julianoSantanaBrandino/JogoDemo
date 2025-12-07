from datetime import datetime

from pygame import font, Rect, KEYDOWN, K_RETURN, K_BACKSPACE

import pygame
from pygame import Surface
from pygame.font import Font

from code.const import COLOR_ORANGE, WIN_WIDTH, WIN_HEIGHT, SCORE_POS, MENU_OPTION, COLOR_BLACK, COLOR_WHITE, COLOR_BLUE
from code.dbproxy import DBProxy


class Score:
    def __init__(self, window: Surface):
        self.window = window
        self.surf = pygame.image.load("./asset/ScoreBg.png").convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)

    def save(self, game_mode: str, player_score: list[int]):
        pygame.mixer_music.load("./asset/Score.mp3")
        pygame.mixer_music.play(-1)
        db_proxy = DBProxy("DBScore")
        name = ""

        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.score_text(text_size=20, text="Press ESC to return",
                            text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 3, WIN_HEIGHT - 20))

            self.score_text(text_size=48, text="YOUR SCORE", text_color=COLOR_ORANGE, text_pos=SCORE_POS["Title"])
            if game_mode == MENU_OPTION[0]:
                score = player_score[0]
                text = "Player 1 enter name(10 characters)"

            if game_mode == MENU_OPTION[1]:
                score = (player_score[0] + player_score[1]) / 2
                text = "Enter team name(10 characters)"

            if game_mode == MENU_OPTION[2]:
                if player_score[0] >= player_score[1]:
                    score = player_score[0]
                    text = "Player 1 enter name(10 characters)"
                else:
                    score = player_score[1]
                    text = "Player 2 enter name(10 characters)"
            self.score_text(text_size=25, text=text, text_color=COLOR_BLACK, text_pos=SCORE_POS["EnterName"])

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == KEYDOWN:
                    if event.key == K_RETURN and len(name) == 4:
                        db_proxy.save({'name': name, 'score': score, 'date': get_formatted_date()})
                        self.show()
                        return

                    elif event.key == K_BACKSPACE:
                        name = name[:-1]
                        pass
                    else:
                        if len(name) < 4:
                            name += event.unicode
            self.score_text(text_size=25, text=name, text_color=COLOR_BLUE, text_pos=SCORE_POS["Name"])
            pygame.display.flip()
            pass

    def show(self):
        pygame.mixer_music.load("./asset/Score.mp3")
        pygame.mixer_music.play(-1)
        self.window.blit(source=self.surf, dest=self.rect)
        self.score_text(text_size=48, text="TOP 10 SCORE", text_color=COLOR_ORANGE, text_pos=SCORE_POS["Title"])
        self.score_text(text_size=25, text="NAME        SCORE       DATE", text_color=COLOR_BLACK,
                        text_pos=SCORE_POS["Label"])
        db_proxy = DBProxy("DBScore")
        list_score = db_proxy.retrieve_top10()
        db_proxy.close()

        for player_score in list_score:
            id_, name, score, date = player_score
            self.score_text(text_size=25, text=f"{name}     {score : 05d}       {date}", text_color=COLOR_BLACK,
                            text_pos=SCORE_POS[list_score.index(player_score
                                                                )])

        while True:
            pygame.display.flip()

            pass

            for event in pygame.event.get():
                self.score_text(text_size=30, text="Press ESC to return to menu",
                                text_color=COLOR_ORANGE, text_pos=(WIN_WIDTH / 4, WIN_HEIGHT - 20))
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return

    def score_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple, ):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter0", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_react: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_react)


def get_formatted_date():
    current_datetime = datetime.now()
    current_time = current_datetime.strftime("%H:%M")
    current_date = current_datetime.strftime("%d/%m/%y")
    return f"{current_time} - {current_date}"
