import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

#initialize pygame
    pygame.init()
#initialize screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
#create a clock to cap the frame rate
    clock = pygame.time.Clock()

    #sprite is a game object
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
#inifinite loop to run game
    while True:
    #Cap to 60 frames per second
        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #Escape key exits
        #keys = pygame.key.get_pressed()
        #if keys[pygame.K_ESCAPE]:
        #   return
        updatable.update(dt)

        for asteroid in list(asteroids):
           if asteroid.collides_with(player):
            log_event("player_hit")
            print("Game Over!")
            sys.exit()
            
        for shot in list(shots):
            for asteroid in list(asteroids):
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.kill()
                    break
    #fill screen with black
        screen.fill("black")
        
        for sprite in drawable:
            sprite.draw(screen)

        log_state()

    #refresh the screen
        pygame.display.flip()
    
        
        

if __name__ == "__main__":
    main()
