from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
import pygame
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle1 = random.uniform(20, 50)
            angle2 = random.uniform(-50, -20)
            new_velocity1 = self.velocity.rotate(angle1)
            new_velocity2 = self.velocity.rotate(angle2)
            radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, radius)
            asteroid1.velocity = new_velocity1 * 1.2
            asteroid2 = Asteroid (self.position.x, self.position.y, radius)
            asteroid2.velocity = new_velocity2 * 1.2
