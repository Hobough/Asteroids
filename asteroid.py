import pygame   
from circleshape import CircleShape
import constants
from logger import log_event
import random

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

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        vect_1 = self.velocity.rotate(angle)
        vect_2 = self.velocity.rotate(-angle)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        ast_1 = Asteroid(self.position.x, self.position.y, new_radius)
        ast_2 = Asteroid(self.position.x, self.position.y, new_radius)
        ast_1.velocity = vect_1 * 1.2
        ast_2.velocity = vect_2 * 1.2