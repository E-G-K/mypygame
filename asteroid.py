import pygame
import circleshape
import random
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_state
from logger import log_event

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            asteroid1 = Asteroid(self.position.x,self.position.y,self.radius-ASTEROID_MIN_RADIUS)
            asteroid2 = Asteroid(self.position.x,self.position.y,self.radius-ASTEROID_MIN_RADIUS)
            asteroid1.velocity = pygame.Vector2(0, 1) * 1.2
            asteroid2.velocity = pygame.Vector2(0, 1) * 1.2
            asteroid1.velocity = asteroid1.velocity.rotate(random.randint(20, 50))
            asteroid2.velocity = asteroid2.velocity.rotate(random.randint(20, 50))
            return


        
