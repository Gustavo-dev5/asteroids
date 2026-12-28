import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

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

    # Groups to update, draw, asteroids and shots
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Pass Player, Asteroid, Asteroidfield and Shots class to groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    asteroidfield = AsteroidField()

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
        updatable.update(dt)

        # Loop to detect collisions between asteroids and the player
        for asteroid in asteroids:
            # Loop to detect collision between asteroids and the shoots
            for shot in shots:
                if asteroid.collides_with(shot) == True:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()


            # If player collisions with asteroid, active log event, print game over and quit game 
            if player.collides_with(asteroid) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()


        # Looping to drawing player
        for sprite in drawable:
            sprite.draw(screen)
            

        # Refresh the screen
        pygame.display.flip()

        # FPS Configuration
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
