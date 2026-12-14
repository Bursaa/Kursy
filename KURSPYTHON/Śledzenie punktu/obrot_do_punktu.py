import pygame
import math
import random
import numpy as np

a = np.array([2, 3, 7, 6])
print(a)


# Inicjalize
pygame.init()

# Create screen
go = True
width = 1200
heigh = 750
screen = pygame.display.set_mode((width, heigh))


class Tower(object):
    def __init__(self):
        self.X = random.randint(100, 1100)
        self.Y = random.randint(100, 650)
        self.size = 70
        self.range = 200
        self.damage = 10

        self.alpha = 0
        self.alpha0 = 0

        self.tower_color = (0, 150, 255)
        tower_pos1 = [self.X + int(self.size / 2), self.Y + int(self.size / 2)]
        tower_pos2 = [self.X - int(self.size / 2), self.Y + int(self.size / 2)]
        tower_pos3 = [self.X - int(self.size / 2), self.Y - int(self.size / 2)]
        tower_pos4 = [self.X + int(self.size / 2), self.Y - int(self.size / 2)]
        self.tower_points = [tower_pos1, tower_pos2, tower_pos3, tower_pos4]

        self.baze_color = (255, 0, 0)
        self.baze_radius = int(self.size/2.5)
        self.baze_points = [self.X, self.Y]

        self.barrel_color = (0, 255, 45)
        barrelx_size = int(self.size * 0.8)
        barrely_size = int(self.size / 5)
        barrel_pos1 = [self.X - barrelx_size, self.Y - int(barrely_size / 2)]
        barrel_pos2 = [self.X - barrelx_size, self.Y + int(barrely_size / 2)]
        barrel_pos3 = [self.X, self.Y + int(barrely_size / 2)]
        barrel_pos4 = [self.X, self.Y - int(barrely_size / 2)]
        self.barrel_points = [barrel_pos1, barrel_pos2, barrel_pos3, barrel_pos4]

    def rotate(self, enemy_pos):
        r = math.sqrt(math.pow((self.X - enemy_pos[0]), 2) + math.pow((self.Y - enemy_pos[1]), 2))
        self.alpha = math.asin((self.Y - enemy_pos[1]) / r)
        if self.X < enemy_pos[0]:
            self.alpha = math.pi - self.alpha
        cos = math.cos(self.alpha - self.alpha0)
        sin = math.sin(self.alpha - self.alpha0)
        self.alpha0 = self.alpha

        for p in self.tower_points:
            px = p[0]
            py = p[1]
            p[0] = (px - self.X) * cos - (py - self.Y) * sin + self.X
            p[1] = (px - self.X) * sin + (py - self.Y) * cos + self.Y
        for p in self.barrel_points:
            px = p[0]
            py = p[1]
            p[0] = (px - self.X) * cos - (py - self.Y) * sin + self.X
            p[1] = (px - self.X) * sin + (py - self.Y) * cos + self.Y

    def show(self):
        pygame.draw.polygon(screen, self.tower_color, self.tower_points)
        pygame.draw.polygon(screen, self.barrel_color, self.barrel_points)
        pygame.draw.circle(screen, self.baze_color, self.baze_points, self.baze_radius)


num_of_towers = 10
tower = [Tower() for i in range(num_of_towers)]

# Enemy
point_pos = [800, 200]
point_size = 10
point_color = (230, 62, 99)


FPS = 2
clock = pygame.time.Clock()
delta = 0.0

running = True
while running:
    screen.fill((0, 0, 0))  # kolorujemy tło

    # obsługa zdarzeń
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    if go:
        for i in range(num_of_towers):
            tower[i].rotate(point_pos)
        go = False

    dt = clock.tick()
    delta += dt/1000
    while delta > 1/FPS:
        delta -= 1/FPS
        point_pos[0] = random.randint(20, width - 20)
        point_pos[1] = random.randint(20, heigh - 20)

        go = True

    # Drawing
    for i in range(num_of_towers):
        tower[i].show()
    pygame.draw.circle(screen, point_color, point_pos, point_size)

    pygame.display.update()
