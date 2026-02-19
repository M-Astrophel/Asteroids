import pygame
import sys




def main():
    from constants import SCREEN_WIDTH 
    from constants import SCREEN_HEIGHT
    from player import Player
    from asteroid import Asteroid
    from asteroidfield import AsteroidField
    from logger import log_event
    from shot import Shot
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    from logger import log_state
    print("Starting Asteroids")
    print (f"Screen width: {SCREEN_WIDTH}")
    print (f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    AsteroidField()

    my_player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    clock = pygame.time.Clock()
    dt = 0

    while 1 == 1:
        log_state()
        screen.fill("black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        
        dt = (clock.tick(60) / 1000)
        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(my_player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shots:
                if a.collides_with(s) == True:
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()

        print (dt)
        for d in drawable:
            d.draw(screen)

        pygame.display.flip()

if __name__ == "__main__":
    main()
