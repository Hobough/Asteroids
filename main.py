import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
import player
import asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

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
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable
    Shot.containers = (updatable, drawable, shots)


    field = AsteroidField()

    ship = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        pygame.Surface.fill(screen, (0, 0, 0))
        updatable.update(dt)
        for check in asteroids:
            if ship.collides_with(check):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            #I actually can't believe this. When I was trying to run the game loop with player.collides_with()
            #I was calling the ENTIRE player.py module instead of the player object. It works now, since it's
            #calling an actual instance instead of an entire file.
        for ast_i in asteroids:
            for shot_i in shots:
                if shot_i.collides_with(ast_i):
                    log_event("asteroid_shot")
                    shot_i.kill()
                    ast_i.split()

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
