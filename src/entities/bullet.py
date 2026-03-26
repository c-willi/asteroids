import pygame
import settings
from entities.entity import Entity

class Bullet(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, settings.BULLET_RADIUS)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, settings.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt