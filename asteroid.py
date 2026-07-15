import pygame   
from circleshape import CircleShape
import constants

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        
        self.position += (self.velocity * dt)
        #velocity is supposed to come from the CircleShape parent class. I *hope* that's what's happening
        #Because I'm not sure why else the instructions would feel the need to point out that that's
        #where it coming from if the constructor already handles it.