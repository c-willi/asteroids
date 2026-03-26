import pygame
import settings
from entities.entity import Entity
from entities.bullet import Bullet

class Player(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, settings.PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown = 0
    
    def shoot(self):
        if self.shoot_cooldown > 0:
            return
        self.shoot_cooldown = settings.PLAYER_SHOOT_COOLDOWN_SECONDS

        bullet = Bullet(self.position.x, self.position.y)
        v = pygame.Vector2(0, 1)
        v = v.rotate(self.rotation)
        v *= settings.PLAYER_SHOOT_SPEED
        bullet.velocity = v
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def move(self, dt):
        v = pygame.Vector2(0, 1)
        v = v.rotate(self.rotation)
        v *= settings.PLAYER_SPEED * dt
        self.position += v
    
    def rotate(self, dt):
        self.rotation += settings.PLAYER_TURN_SPEED * dt

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), settings.LINE_WIDTH)
    
    def update(self, dt):
        self.shoot_cooldown -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]: self.rotate(-dt)
        if keys[pygame.K_d]: self.rotate(dt)
        if keys[pygame.K_w]: self.move(dt)
        if keys[pygame.K_s]: self.move(-dt)
        if keys[pygame.K_SPACE]: self.shoot()