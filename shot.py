import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius)
        #Is the SHOT_RADIUS being properly passed via self.radius?

    def update(self, dt):
        self.position += (self.velocity * dt)