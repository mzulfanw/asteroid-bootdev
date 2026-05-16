import pygame
import constants
import sys
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    AsteroidField()

    score = 0
    lives = constants.INITIAL_LIVES
    font = pygame.font.SysFont(None, constants.SCORE_FONT_SIZE)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)

        # Collision detection
        player_hit = False
        for asteroid in list(asteroids):
            if player.collides_with(asteroid):
                log_event("player_hit")
                lives -= 1
                if lives <= 0:
                    print("Game over! Final Score:", score)
                    sys.exit()
                # Respawn player in center
                player.position = pygame.Vector2(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
                player.velocity = pygame.Vector2(0, 0)
                player.rotation = 0
                player.shoot_cooldown = 0
                break
            for shot in list(shots):
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    score += constants.POINTS_PER_ASTEROID

        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        # Draw score and lives
        score_text = font.render(f"Score: {score}", True, (255,255,255))
        lives_text = font.render(f"Lives: {lives}", True, (255,255,255))
        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (10, 10 + constants.SCORE_FONT_SIZE + 5))
        pygame.display.flip()
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
