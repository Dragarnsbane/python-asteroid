import pygame
from constants import *
from logger import log_state
from player import Player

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

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0
#inifinite loop to run game
    while True:

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    #fill screen with black
        screen.fill("black")

        player.draw(screen)

    #refresh the screen
        pygame.display.flip()
    #Cap to 60 frames per second
        dt = clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()
