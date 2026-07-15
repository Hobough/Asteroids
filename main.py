import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
import player
import asteroid
from asteroidfield import AsteroidField

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable

    field = AsteroidField()

    ship = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        pygame.Surface.fill(screen, (0, 0, 0))
        updatable.update(dt)
        for i in drawable:
            i.draw(screen)
        #INTERESTING THING TO NOTE: If a variable which you expect to be changing is white instead of green,
        #that means it's not changing. Check if your variable is actually returning its work.
        pygame.display.flip()
        dt = clock.tick(60) / 1000

        #ALWAYS keep this check at the end of this loop, otherwise the x button on the window won't work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        

if __name__ == "__main__":
    main()
