import sys
import pygame
import player
import asteroidfield
import asteroid
import shot
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from logger import log_event

def main():
    print(f"Starting Asteroids with pygame version:{pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    running = True
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    shot.Shot.containers = (shots, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    player.Player.containers = (updatable,drawable)
    p1 = player.Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    myasteroidField = asteroidfield.AsteroidField()

    while running:
        log_state()
        for event in pygame.event.get():
            screen.fill("black")
            for item in updatable:
                item.update(dt)
            for item in drawable:
                item.draw(screen)
            for item in asteroids:
                if p1.collides_with(item):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
                for shotItem in shots:
                    if item.collides_with(shotItem):
                        log_event("asteroid_shot")
                        shotItem.kill()
                        item.split()
            
            pygame.display.flip()
            if event.type == pygame.QUIT:
                running = False
                return
            pass
        dt = clock.tick(60)/1000
if __name__ == "__main__":
    main()
