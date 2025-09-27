import pygame
from circleshape import *
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position +=(self.velocity * dt)
    
    def spilt(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        random_angle = random.uniform(20, 50)


        r1 = self.velocity.rotate(random_angle)
        r2 = self.velocity.rotate(-random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        a =Asteroid(self.position.x,self.position.y,new_radius)
        a.velocity =r1 *1.2
        a =Asteroid(self.position.x,self.position.y,new_radius)
        a.velocity =r2 *1.2

        
