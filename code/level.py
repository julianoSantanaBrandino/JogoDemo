#!/usr/bin/python
# -*- coding: utf-8 -*-
import random
import sys

import pygame
from pygame import Surface, Rect
from code.player import Player
from pygame.font import Font
from code.gameover import GameOver
from code.vitoria import Vitoria1, Vitoria2, Empate
from code.const import WIN_HEIGHT, COLOR_WHITE, MENU_OPTION, EVENT_ENEMY, SPAWN_TIME, COLOR_GREEN, COLOR_CYAN, \
    EVENT_TIMEOUT, TIMEOUT_STEP, TIMEOUT_LEVEL
from code.enemy import Enemy
from code.entity import Entity
from code.entityFactory import EntityFactory
from code.entity_mediator import EntityMediator


class Level:
    def __init__(self, window: Surface, name: str, game_mode: str, player_score: list[int]):

        self.timeout = TIMEOUT_LEVEL
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity(self.name + "Bg"))
        player = EntityFactory.get_entity("Player1")
        player.score = player_score[0]
        self.entity_list.append(player)

        if game_mode in [MENU_OPTION[1], MENU_OPTION[2]]:
            player = EntityFactory.get_entity("Player2")
            player.score = player_score[1]
            self.entity_list.append(player)
        pygame.time.set_timer(EVENT_ENEMY, SPAWN_TIME)
        pygame.time.set_timer(EVENT_TIMEOUT, TIMEOUT_STEP)

    def run(self, player_score: list[int]):
        pygame.mixer_music.load(f"./asset/{self.name}.mp3")
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()
                if ent.name == "Player1" or ent.name == "Player2":
                    shoot = ent.shoot()
                    if shoot is not None:
                        self.entity_list.extend(shoot)
                if ent.name == "Player1":
                    self.level_text(text_size=14, text=f"Player1 - health: {ent.health} | Score: {ent.score}",
                                    text_color=COLOR_GREEN,
                                    text_pos=(10, 25))
                if ent.name == "Player2":
                    self.level_text(text_size=14, text=f"Player2 - health: {ent.health} | Score: {ent.score}",
                                    text_color=COLOR_CYAN,
                                    text_pos=(10, 45))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_ENEMY:
                    choice = random.choice(("Enemy1", "Enemy2"))
                    self.entity_list.append(EntityFactory.get_entity(choice))
                if event.type == EVENT_TIMEOUT:
                    self.timeout -= TIMEOUT_STEP
                    if self.timeout == 0:
                        for ent in self.entity_list:
                            if isinstance(ent, Player) and ent.name == "Player1":
                                player_score[0] = ent.score
                            if isinstance(ent, Player) and ent.name == "Player2":
                                player_score[1] = ent.score

                        return True

                found_player = False
                for ent in self.entity_list:
                    if isinstance(ent, Player):
                        found_player = True

                if self.game_mode == MENU_OPTION[2]:

                    if len([ent for ent in self.entity_list if isinstance(ent, Player)]) < 2:

                        if any(ent.name == "Player1" for ent in self.entity_list):
                            Vitoria1(self.window, "Player 1 Venceu!").run()
                        elif any(ent.name == "Player2" for ent in self.entity_list):
                            Vitoria2(self.window, "Player 2 Venceu!").run()
                        else:
                            Empate(self.window, "Empate!").run()

                        return False
                if not found_player:
                    game_over = GameOver(self.window)
                    game_over.run()
                    return False
            # print Text
            # self.level_text(text_size=14, text=f"{self.name} - Timeout: {self.timeout / 100 :.1f}s",
            #                text_color=COLOR_WHITE, text_pos=(10, 5))
            # self.level_text(text_size=14, text=f"fps{clock.get_fps() :.0f}", text_color=COLOR_WHITE,
            #                text_pos=(10, WIN_HEIGHT - 20))
            # elf.level_text(text_size=14, text=f"entidades: {len(self.entity_list)}", text_color=COLOR_WHITE,
            #              text_pos=(10, WIN_HEIGHT - 20))
            pygame.display.flip()

            # collisions
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)

    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple, ):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter0", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_react: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_react)
