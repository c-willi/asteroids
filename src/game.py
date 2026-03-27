# loopin
import pygame
import settings
from asteroidfield import AsteroidField
from entities.asteroid import Asteroid
from entities.bullet import Bullet
from entities.player import Player

# runs the main loop
def run():
    pygame.init()

    # window/clock
    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    # font
    font = pygame.freetype.Font(None, 24)

    # create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    players = pygame.sprite.Group()

    # set class containers
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (updatable, drawable, asteroids)
    Bullet.containers = (updatable, drawable, bullets)
    Player.containers = (updatable, drawable, players)

    # create asteroid field
    asteroid_field = AsteroidField()

    # create player
    player = Player(settings.SCREEN_WIDTH / 2, settings.SCREEN_HEIGHT / 2)
    score = 0
    health = 100
    lives = 3
    
    # the game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        screen.fill("black") # reset screen

        # render ui text stuff
        font.render_to(screen, (0,0), f"SCORE: {score}", None, "orange")
        font.render_to(
            screen,
            (settings.SCREEN_WIDTH / 2, 0),
            f"HEALTH: {health}",
            None,
            "orange"
        )
        font.render_to(
            screen,
            (settings.SCREEN_WIDTH-80, 0),
            f"LIVES: {lives}",
            None,
            "orange"
        )

        # updates
        updatable.update(dt)

        # collision check
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                health -= asteroid.get_damage()
                if health <= 0:
                    if lives <= 0:
                        player.kill()
                        running = False
                    lives -= 1
                    health = 100
            for bullet in bullets:
                if bullet.collides_with(asteroid):
                    score += asteroid.split()
                    bullet.kill()
        
        for d in drawable:
            d.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    pygame.quit()

        

