import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        # Draws the asteroid
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        # Move
        self.position += self.velocity * dt

    def split(self):
        # Destroy this asteroid
        self.kill()

        # If this asteroid is small, just return
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Generate a random angle for splitting
        angle = random.uniform(20, 50)

        # Create new velocities rotated by +angle and -angle
        vel1 = self.velocity.rotate(angle) * 1.2
        vel2 = self.velocity.rotate(-angle) * 1.2

        # Compute new smaller radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new asteroids at current position
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = vel1

        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = vel2