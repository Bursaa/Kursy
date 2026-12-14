import pygame, sys
import numpy as np

max_tps=500

pygame.init()
screen = pygame.display.set_mode((1280,720)) #tworzenie okna
kwadrat=pygame.Rect(1,50,50,50)#argumenty to x,y,szer,wys

clock=pygame.time.Clock()
delta=0.0 #aktualny czas działania programu

while True:
    #obsługa zdarzeń
    for event in pygame.event.get(): #zbieranie wszystkich wydarzeń w czasie działania programy
        if event.type==pygame.QUIT: #jesli nacisniemy przycisk zamykania
            sys.exit(0) # wyjscie
        elif event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE: #event.keydown- sprawdzamy czy nacisnieta została klawiatura a potem jaki przycisk na niej nacisnelismy
            sys.exit(0)

    #ticking
    dt = clock.tick() #czas między klatkami
    delta+=dt/1000 #konwertujemy na sekundy
    while delta>1/max_tps: #petla wykonwyać sie bedzie max_tps razy na sekunde
        delta-=1/max_tps
        # checking input
        keys = pygame.key.get_pressed()  # tablica przechowywująca dane o tym czy w danym momencie dany klawisz jest przycickany
        if keys[pygame.K_d]:
            kwadrat.x += 1
        if keys[pygame.K_a]:
            kwadrat.x -= 1
        if keys[pygame.K_s]:
            kwadrat.y += 1
        if keys[pygame.K_w]:
            kwadrat.y -= 1
        print("Hey")

    #Drawing
    screen.fill((0,0,0)) #kolorujemy tło
    color=(0,150,255)
    pygame.draw.rect(screen,color,kwadrat) #rysowanie kwadratu
    pygame.display.flip()  #tak jakby pokazujemy