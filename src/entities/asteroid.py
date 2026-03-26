import random
import pygame
import settings
from entities.entity import Entity

class Asteroid(Entity):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def get_damage(self):
        return self.radius

    def split(self):
        self.kill()
        if self.radius <= settings.ASTEROID_MIN_RADIUS:
            return 100
        
        split_angle = random.uniform(20, 50)
        v1 = self.velocity.rotate(split_angle)
        v2 = self.velocity.rotate(-split_angle)
        radius = self.radius - settings.ASTEROID_MIN_RADIUS

        a1 = Asteroid(self.position.x, self.position.y, radius)
        a2 = Asteroid(self.position.x, self.position.y, radius)
        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2

        return 0

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, settings.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt