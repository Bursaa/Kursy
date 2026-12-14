import pygame
from network import Network
import sys
import os


display_width = 500
display_height = 500
win = pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption("Client")


def redrawWindow(window, player1, player2):
    window.fill((255, 255, 255))
    player1.draw(win)
    player2.draw(win)
    pygame.display.update()


def main():
    running = True
    network = Network()
    player1 = network.getP()

    clock = pygame.time.Clock()

    while running:
        clock.tick(60)
        player2 = network.send(player1)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()

        keys = pygame.key.get_pressed()
        player1.move(keys)
        redrawWindow(win, player1, player2)


main()
