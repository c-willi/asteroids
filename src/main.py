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

    # background
    background = pygame.Surface(screen.get_size())
    background = background.convert()
    background.fill("black")

    # font
    font = pygame.font.Font(None, 32)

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
    score = 0

    # display score
    font = pygame.font.Font(None, 48)
    score_text = font.render(f"SCORE: {score}", True, "white", "blue")
    score_text_pos = score_text.get_rect(x=20, y=20)
    background.blit(score_text, score_text_pos)

    # game loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        score_text = font.render(f"SCORE: {score}", True, "white", "blue")
        background.blit(score_text, score_text_pos)
        screen.blit(background, (0, 0))

        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                print("Game over!")
                running = False
            for bullet in bullets:
                if bullet.collides_with(asteroid):
                    score += asteroid.split()
                    bullet.kill()
        
        for d in drawable:
            d.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000
            
    pygame.quit()

if __name__ == "__main__":
    main()