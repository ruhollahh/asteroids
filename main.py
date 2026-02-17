import sys
import pygame
import constants
import logger
import player
import asteroid
import asteroidfield
import shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, updatable, drawable)

    player_x = constants.SCREEN_WIDTH / 2
    player_y = constants.SCREEN_HEIGHT / 2
    player1 = player.Player(player_x, player_y)

    asteroidfield.AsteroidField()

    while True:
        logger.log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        updatable.update(dt)

        for roid in asteroids:
            if roid.collides_with(player1):
                logger.log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot_fired in shots:
                if roid.collides_with(shot_fired):
                    logger.log_event("asteroid_shot")
                    roid.split()
                    shot_fired.kill()

        for item in drawable:
            item.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
