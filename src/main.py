import pygame
import game
from asteroidfield import AsteroidField
from entities.asteroid import Asteroid
from entities.bullet import Bullet
from entities.player import Player
from settings import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    game.run()

if __name__ == "__main__":
    main()