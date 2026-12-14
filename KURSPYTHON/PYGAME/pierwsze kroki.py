import pygame,sys

print(pygame.__version__)

screen = pygame.display.set_mode((1280,720)) #tworzenie okna

while True:
    #obsługa zdarzeń
    for event in pygame.event.get(): #zbieranie wszystkich wydarzeń w czasie działania programy
        if event.type==pygame.QUIT: #jesli nacisniemy przycisk zamykania
            sys.exit(0) # wyjscie

    #Drawing
    color=(0,150,255)
    kwadrat=pygame.Rect(10,50,200,100) #argumenty to x,y,szer,wys

    pygame.draw.rect(screen,color,kwadrat) #rysowanie kwadratu
    pygame.display.update()  #tak jakby pokazujemy




