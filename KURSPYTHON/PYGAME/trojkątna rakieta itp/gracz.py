import pygame
from pygame.math import Vector2


class Gracz(object):

    def __init__(self, game):
        self.game = game
        self.speed = 1.3
        self.gravity = 0.5

        size = self.game.screen.get_size()


        self.pos = Vector2(size[0]/2, size[1]/2)  # pozycja po x oraz y
        self.vel = Vector2(0, 0)  # prędkość po x oraz y
        self.acc = Vector2(0, 0)  # przyśpieszenie po x oraz y

    def add_force(self, force):
        self.acc += force

    def tick(self): #pseudo fizyka naszej rakiety
        # Inputs
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_w]:
            self.add_force(Vector2(0,-self.speed))
        if pressed[pygame.K_s]:
            self.add_force(Vector2(0,self.speed))
        if pressed[pygame.K_a]:
            self.add_force(Vector2(-self.speed,0))
        if pressed[pygame.K_d]:
            self.add_force(Vector2(self.speed,0))


        #Phisics
        self.vel *= 0.9 #tworzymy coś typu opór powietrza
        self.vel -= Vector2(0, -self.gravity)
        self.vel += self.acc
        self.pos += self.vel
        self.acc *= 0

    def draw(self):
        #Base triangle
        points = [Vector2(0, 30), Vector2(5, 5), Vector2(-5, 5)]

        #rotate position
        angle = self.vel.angle_to(Vector2(0,1))
        points = [p.rotate(angle+180) for p in points]

        #Fix y
        points = [Vector2(p.x,p.y*-1) for p in points]

        #Add position
        points=[Vector2(self.pos+p*5) for p in points]

        #draw triangle
        pygame.draw.polygon(self.game.screen, self.game.box_color,points)  # rysowanie posataci
