import pygame
import constants
from player import Player
from asteroid import Asteroid
from Asteroid_Field import AsteroidField
from shot import Shot

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    #Clock
    clock = pygame.time.Clock()
    dt = 0

    #Sprites
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroid = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Containers
    Player.containers = (updatables, drawables)
    Asteroid.containers = (asteroid, updatables, drawables)
    AsteroidField.containers = (updatables,)
    Shot.containers = (shots, updatables, drawables)

    # Create the player in the middle
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2) 
    asteroid_field = AsteroidField()


    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        updatables.update(dt)

        for ast in asteroid:
            if player.collides_with(ast):
                print("Game Over!")
                pygame.quit()
                return
            
        for ast in asteroid:
            for bullet in shots:
                if ast.collides_with(bullet):
                    ast.split()
                    bullet.kill()

	    #Fills screen and populate player
        screen.fill((0, 0, 0))
        for obj in drawables:
            obj.draw(screen)

	    #Refresh the screen
        pygame.display.flip()	

        dt = clock.tick(60) / 1000 #limit FPS


if __name__ == "__main__":
    main()
