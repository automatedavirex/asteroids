import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

print("main loaded from:", __file__)

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    afield = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    

    player_x = SCREEN_WIDTH / 2
    player_y = SCREEN_HEIGHT / 2
    player_1 = Player(player_x, player_y)
    
    

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        

    
        screen.fill("black")        
        
        #player_1.draw(screen)
        
        for item in drawable:
            item.draw(screen)

        pygame.display.flip()
        

        dt = clock.tick(60)/1000
        #player_1.update(dt)
        updatable.update(dt)
        
        for asteroid in asteroids:
            if(asteroid.collides_with(player_1)):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if(shot.collides_with(asteroid)):
                    log_event("asteroid_shot")
                    #shot.kill()
                    asteroid.split()




if __name__ == "__main__":
    main()
