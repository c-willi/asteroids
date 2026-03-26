import pygame
from asteroidfield import AsteroidField
from entities.asteroid import Asteroid
from entities.bullet import Bullet
from entities.player import Player
from settings import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    print("Starting Asteroids...")
    print(f"Resolution {SCREEN_WIDTH}x{SCREEN_HEIGHT}")

    #setup
    running = True
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    # set containers
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (updatable, drawable, asteroids)
    Bullet.containers = (updatable, drawable, bullets)
    Player.containers = (updatable, drawable)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # game loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                print("Game over!")
                running = False
            for bullet in bullets:
                if bullet.collides_with(asteroid):
                    asteroid.split()
                    bullet.kill()
        
        for d in drawable:
            d.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000
            
    pygame.quit()

if __name__ == "__main__":
    main()