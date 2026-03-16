import pygame 
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    #import os
    #os.environ['SDL_AUDIODRIVER'] = 'dummy'
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    asteroidfield = AsteroidField()

    while True:
       log_state()
       for event in pygame.event.get():
           #print(event)
           if event.type == pygame.QUIT:
               return
        
       screen.fill("black")
       
       updatable.update(dt)

       for asteroid in asteroids:
          if asteroid.collides_with(player):
            #distance = asteroid.position.distance_to(player.position)
            #print(f"Asteroid: {asteroid.position}, Player: {player.position}, Distance: {distance}, Radii sum: {asteroid.radius + player.radius}")
            print("Game over!")
            log_event("player_hit")
            sys.exit()

       for asteroid in asteroids:
           for shot in shots:
               if asteroid.collides_with(shot):
                   log_event("asteroid_shot")
                   asteroid.split()
                   shot.kill()
              
    
       
       for sprite in drawable:
           sprite.draw(screen)
        
       pygame.display.flip()
       dt = clock.tick(60)
       dt /= 1000

    #print("Starting Asteroids with pygame version: 2.6.1")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    


if __name__ == "__main__":
    main()
