import pygame
from constants import *
from logger import log_state

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

#initialize pygame
    pygame.init()

#initialize screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#inifinite loop to run game
    while True:

        log_state()
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                return

    #fill screen with black
        screen.fill("black")

    #refresh the screen
        pygame.display.flip()


if __name__ == "__main__":
    main()
