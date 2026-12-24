import pygame
from constants import LINE_WIDTH


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def update(self, dt: float) -> None:
        # must override
        pass

    # Função de colisão
    def collides_with(self, other: object) -> bool:
        # Distancia entre a posição de um objeto para o outro
        distance = self.position.distance_to(other.position)

        # Lógica de colisão, se True colidiu, se False não colidiu
        if distance <= self.radius + other.radius:
            return True
        else:
            return False
        
"""
teste1 = CircleShape(20, 15, 5)
teste2 = CircleShape(100, 100, 5)

print(teste1.collides_with(teste2))
"""