import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():

	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	pygame.init()

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	asteroids = pygame.sprite.Group()
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	shots = pygame.sprite.Group()
	Shot.containers = (shots, updatable, drawable)

	AsteroidField()

	player_position = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

	Clock = pygame.time.Clock()
	dt = 0.0

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
				
		screen.fill("black", rect=None, special_flags=0)
		updatable.update(dt)
		for a in asteroids:
			if player_position.collides_with(a) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()
		for a in asteroids:
			for s in shots:
				if s.collides_with(a) == True:
						log_event("asteroid_shot")
						a.split(), s.kill()
		for sprite in drawable:
			sprite.draw(screen)
		pygame.display.flip()

		dt = Clock.tick(60) / 1000






if __name__ == "__main__":
	main()
