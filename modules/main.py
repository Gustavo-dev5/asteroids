import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # init program
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Vars FPS configuration
    clock = pygame.time.Clock()
    dt = 0.0

    # Create player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Game loop: drawing the game to the screen
    while True:
        # Logs
        log_state()

        # Looping for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Screen looks like black
        screen.fill("black")

        # Player in center of screen
        player.update(dt)
        player.draw(screen)

        # Refresh the screen
        pygame.display.flip()

        # FPS Configuration
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
