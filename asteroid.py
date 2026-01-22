from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(screen, 'white', (int(self.position.x), int(self.position.y)), self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # Splits the asteroid into two smaller asteroids if possible
        self.kill()  # Remove the original asteroid
        if self.radius <= ASTEROID_MIN_RADIUS:  # Minimum size to split
            return
        log_event("asteroid_split")
        v1 = self.velocity.rotate(random.uniform(20, 50))
        v2 = self.velocity.rotate(random.uniform(-50, -20))
        v1_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, v1_radius)
        asteroid1.velocity = v1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, v1_radius)
        asteroid2.velocity = v2 * 1.2

