import pygame

# inicializando Pygame
pygame.init()

# Linha de comando para criar a janela grafica
window = pygame.display.set_mode(size=(1000 / 500))

# loop de repetição
while True
    # Check para todos os eventos
    for even in pygame.event.get():
        if even.type == pygame.QUIT: # Evento para fechar a janela clicando no "X"
            pygame.quit() # Fecha a janela
            quit() # Finaliza o pygame