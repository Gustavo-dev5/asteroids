from circleshape import CircleShape
from constants import ( PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS)
from shot import Shot
import pygame

class Player(CircleShape):
    def __init__(self, x, y) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    # Method to player rotation
    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    # Method to player move back and forth
    def move(self, dt: float) -> None: 
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector


    # Method to configuration the movimentation of player
    def update(self, dt: float) -> None:

        # Configuration of Rate Limit
        self.shoot_timer -= dt

        # Configuration of keys
        keys = pygame.key.get_pressed()

        # Rotate to left, if a pressed
        if keys[pygame.K_a]:
            self.rotate(-dt)

        # Rotate to right, if d pressed   
        if keys[pygame.K_d]:
            self.rotate(dt)

        # move to back, if s pressed
        if keys[pygame.K_s]:
            self.move(-dt)

        # move to forth, if w pressed
        if keys[pygame.K_w]:
            self.move(dt)

        # Key to quit game
        if keys[pygame.K_LCTRL]:
            pygame.quit()

        # Key to shoot
        if keys[pygame.K_SPACE]:
            self.shoot()

    # Method to shoot
    def shoot(self) -> None:
        # Rate Limit
        if self.shoot_timer > 0:
            return None
        else:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        # Create shoots
        shot = Shot(self.position[0], self.position[1])
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        
        

    