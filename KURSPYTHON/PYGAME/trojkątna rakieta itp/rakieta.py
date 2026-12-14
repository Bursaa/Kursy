import pygame
import sys
from gracz import Gracz


class Game(object):
    def __init__(self):  # wykonuj przy utworzeniu klasy
        # Konfiguracja
        self.tps_max = 70.0
        self.box_color = (0, 150, 255)

        # inicjalizacja
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))  # tworzenie okna
        self.tps_clock = pygame.time.Clock()
        self.tps_delta = 0.0  # aktualny czas działania programu
        self.player = Gracz(self)  # argumentem jest cała klasa Game()wraz ze zmiennymi

        while True:
            # obsługa zdarzeń
            for event in pygame.event.get():  # zbieranie wszystkich wydarzeń w czasie działania programy
                if event.type == pygame.QUIT:  # jesli nacisniemy przycisk zamykania
                    sys.exit(0)  # wyjscie

            # event.keydown- sprawdzamy czy nacisnieta została klawiatura a potem jaki przycisk na niej nacisnelismy
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    sys.exit(0)

            # ticking
            self.dt = self.tps_clock.tick()  # czas między klatkami
            self.tps_delta += self.dt / 1000  # zliczamy czas konwertujemy na sekundy
            while self.tps_delta > 1 / self.tps_max:  # petla wykonwyać sie bedzie max_tps razy na sekunde
                self.tick()
                self.tps_delta-=1/self.tps_max


            #drawing
            self.screen.fill((0, 0, 0))  # kolorujemy tło
            self.draw()
            pygame.display.flip()  # tak jakby pokazujemy





    def tick(self): #wykonuj tps_max razy na sekund
        # checking input
         self.player.tick()






    def draw(self): #rysuj najszybciej jak sie da
        self.player.draw()







if __name__== "__main__":
    Game()






