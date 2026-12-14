import pygame, sys
import numpy as np
import random
from pygame.locals import *


rozmiar = 700
bok = 20

pygame.init()
plansza = pygame.display.set_mode((rozmiar, rozmiar))
pygame.display.set_caption('Snake')

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (129, 187, 129)
GRAY = (225, 225, 225)
RED = (255, 0, 0)
BETTER_GREEN = (0, 255, 0)
BLUE = (0, 0, 255)



FPS = 100
fpsClock = pygame.time.Clock()

def teren():
    plansza.fill(BLUE)
    pygame.draw.rect(plansza, BLACK,(0, 0, bok, rozmiar))
    pygame.draw.rect(plansza, BLACK,(rozmiar-bok, 0, bok, rozmiar))
    pygame.draw.rect(plansza, BLACK,(0, 0, rozmiar, bok))
    pygame.draw.rect(plansza, BLACK,(0, rozmiar-bok, rozmiar, bok))
    for i in range(int((rozmiar-2*bok)/bok)+1):
        pygame.draw.line(plansza, WHITE, (bok*(i+1), bok), (bok*(i+1), rozmiar-bok), 1)
        pygame.draw.line(plansza, WHITE, (bok, bok*(i+1)), (rozmiar-bok, bok*(i+1)), 1)



def start():
    font = pygame.font.SysFont("monospace", 30)
    l_name = font.render("SNAKE", 1, BLACK)
    l_sp = font.render("1 - Singleplayer", 1, BLACK)
    l_mp = font.render("2 - Multiplayer", 1, BLACK)
    l_exit = font.render("3 - Wyjdź", 1, BLACK)
    while True:
        plansza.fill(BETTER_GREEN)
        

        plansza.blit(l_name, (int(rozmiar/2 - 60), int(rozmiar/5)))
        plansza.blit(l_sp, (int(rozmiar/2 - 200), int(2* rozmiar/3)))
        plansza.blit(l_mp, (int(rozmiar/2 - 200), int(2* rozmiar/3)+50))
        plansza.blit(l_exit, (int(rozmiar/2 - 200), int(2* rozmiar/3)+100))
        

        
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    main()
                if event.key == pygame.K_2:
                    pass
                if event.key == pygame.K_3:
                    pygame.quit()
                    sys.exit()
            
        pygame.display.update()
        fpsClock.tick(FPS)





def koniec(dlugosc):
    font = pygame.font.SysFont("monospace", 30)
    l_end = font.render("KONIEC GRY", 1, BLACK)
    l_score = font.render(("Osiągnięta długość: "+ str(dlugosc)), 1, BLACK)
    l_newgame = font.render("1 - Nowa gra", 1, BLACK)
    l_exit = font.render("2 - Wyjdź", 1, BLACK)
    while True:
        plansza.fill(BETTER_GREEN)
        
        plansza.blit(l_end, (int(rozmiar/2 - 100), int(rozmiar/5-50)))
        plansza.blit(l_score, (int(rozmiar/2 - 200), int(rozmiar/5)))
        plansza.blit(l_newgame, (int(rozmiar/2 - 100), int(2* rozmiar/3)))
        plansza.blit(l_exit, (int(rozmiar/2 - 100), int(2* rozmiar/3)+50))
        

        
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    start()
                if event.key == pygame.K_2:
                    pygame.quit()
                    sys.exit()
            
        pygame.display.update()
        fpsClock.tick(FPS)


def pauza(dlugosc):
    powrot = False
    font = pygame.font.SysFont("monospace", 30)
    l_end = font.render("PAUZA", 1, BLACK)
    l_score = font.render(("Osiągnięta długość: "+ str(dlugosc)), 1, BLACK)
    l_newgame = font.render("1 - Wróć do gry", 1, BLACK)
    l_exit = font.render("2 - Wyjdź", 1, BLACK)
    while True:
        plansza.fill(BETTER_GREEN)
        
        plansza.blit(l_end, (int(rozmiar/2 - 100), int(rozmiar/5-50)))
        plansza.blit(l_score, (int(rozmiar/2 - 200), int(rozmiar/5)))
        plansza.blit(l_newgame, (int(rozmiar/2 - 100), int(2* rozmiar/3)))
        plansza.blit(l_exit, (int(rozmiar/2 - 100), int(2* rozmiar/3)+50))
        

        
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1 or event.key == pygame.K_ESCAPE:
                    powrot = True
                if event.key == pygame.K_2:
                    pygame.quit()
                    sys.exit()

        if powrot == True:
            break
        pygame.display.update()
        fpsClock.tick(FPS)
        






def main():
    #zmienne
    v = [1, 0]
    tab = []
    dlugosc = 3

    x = 17
    y = 17
    
    tab = np.zeros((int((rozmiar-2*bok)/20), int((rozmiar-2*bok)/20)))
    essen = np.array([[None, None],
                     [None, None],
                     [None, None],
                     [None, None],
                     [None, None],
                     [None, None],
                     [None, None],
                     [None, None],
                     [None, None],
                     [None, None]])
    n_essen = 0

    licznik = 0
    tab += 5
    przegrana = False

    while True:
        licznik += 1
    
        teren()

        #żarcie
        if licznik % 300 == 0 and n_essen <= 13:
            xz = random.randint(0, int((rozmiar-2*bok)/20-1))
            yz = random.randint(0, int((rozmiar-2*bok)/20-1))
            n_essen += 1
            for i in range(10):
                if essen[i][0] is None:
                    essen[i][0] = xz
                    essen[i][1] = yz
                    break
        

        #grubas-maker
        for i in range(10):
            if essen[i][0] is not None:
                pygame.draw.rect(plansza, RED, ((essen[i][0]+1) * 20, (essen[i][1]+1) * 20, bok, bok))
                if essen[i][0] == x and essen[i][1] == y:
                    essen[i][0] = None
                    essen[i][1] = None
                    n_essen -= 1
                    dlugosc += 1

        #ogon
        for xi in range(int((rozmiar-2*bok)/20)):
            for yi in range(int((rozmiar-2*bok)/20)):
                if tab[xi][yi] <= dlugosc + 1:
                    pygame.draw.rect(plansza, BETTER_GREEN, ((xi+1) * 20, (yi+1) * 20, bok, bok))
    
        #głowa
        pygame.draw.rect(plansza, GRAY, ((x+1) * 20, (y+1) * 20, bok, bok))
        if licznik % 15 == 0:
            x += v[0] 
            y += v[1]
        
        
            #przegrana przez wyjście z pola
            if x >= int((rozmiar-2*bok)/20) or y >= int((rozmiar-2*bok)/20) or x < 0 or y < 0:
                koniec(dlugosc)

            if tab[x][y] <= dlugosc:
                przegrana = True
            
            tab[x][y] = 0
            tab += 1

    
    

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and licznik > 30:
                if event.key == K_ESCAPE:
                    pauza(dlugosc)
                if event.key == pygame.K_w:
                    if v == [0, 1]:
                        przegrana = True
                    v = [0, -1]
                if event.key == K_s:
                    if v == [0, -1]:
                        przegrana = True
                    v = [0, 1]
                if event.key == K_d:
                    if v == [-1, 0]:
                        przegrana = True
                    v = [1, 0]
                if event.key == K_a:
                    if v == [1, 0]:
                        przegrana = True
                    v = [-1, 0]
     

        #przegrana
        if przegrana == True:
            koniec(dlugosc)

        #zegar
        pygame.display.update()
        fpsClock.tick(FPS)



#inicjacja
start()