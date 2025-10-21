import pygame
import sys
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2    
    updatable = pygame.sprite.Group()   
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable, )
    Shot.containers = (shots, updatable, drawable)
    
    player = Player(x, y)
    asteroids_field = AsteroidField()
    
    while True:  
        for event in pygame.event.get():
            if event.type == pygame.QUIT:                    
                return     
        dt = clock.tick(60) / 1000
        
        updatable.update(dt)
        
        for aster in asteroids:
            if aster.collisions(player):
                print("Game over!") 
                sys.exit()             
        
        for aster in asteroids:
            for shot in shots:
                if aster.collisions(shot):
                    aster.split()
                    shot.kill()

        screen.fill("black")  
        
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()






if __name__ == "__main__":
    main()
