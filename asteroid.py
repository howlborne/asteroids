import pygame
from circleshape import *
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        return pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
        else:
            angle = random.uniform(20, 50)
            xx = self.position[0]
            yy = self.position[1]
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            vect_1 = self.velocity.rotate(angle)
            vect_2 = self.velocity.rotate(-angle)
            
            asteroid_1 = Asteroid(xx, yy, new_radius)
            asteroid_2 = Asteroid(xx, yy, new_radius)
            asteroid_1.velocity = vect_1 * 1.2
            asteroid_2.velocity = vect_2 * 1.2
            

            self.kill()


        





