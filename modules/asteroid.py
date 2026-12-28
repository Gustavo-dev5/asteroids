import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    # Constructor
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    # Draw asteroids
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    # Asteroids movimentation
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    # Method to split asteroids
    def split(self) -> None:
        # Kill the asteroid that collision
        self.kill()

        # Small asteroid, just kill
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        else:
            log_event("asteroid_split")
            number_aletory = random.uniform(20, 50)

            vector_one = self.velocity.rotate(number_aletory)
            vector_two = self.velocity.rotate(-number_aletory)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            asteroid_one = Asteroid(self.position[0], self.position[1], new_radius)
            asteroid_two = Asteroid(self.position[0], self.position[1], new_radius)

            asteroid_one.velocity = vector_one * 1.2
            asteroid_two.velocity = vector_two * 1.2








