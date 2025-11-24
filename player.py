
import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED
from circleshape import CircleShape

print("pygame version:", pygame.__version__)

class Player(CircleShape):
    print("Player class loaded from:", __file__)

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0

#def draw(self, screen):
 #   pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

def draw(self, screen):
    points = self.triangle()
    print("triangle points:", points)  # debug
    pygame.draw.polygon(screen, "white", points, LINE_WIDTH)

#def triangle(self):
 #   forward = pygame.Vector2(0, 1).rotate(self.rotation)
  #  right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
   # a = self.position + forward * self.radius
    #b = self.position - forward * self.radius - right
    #c = self.position - forward * self.radius + right
    #return [a, b, c]    

def triangle(self):
    forward = pygame.Vector2(0, 1).rotate(self.rotation)
    right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
    a = self.position + forward * self.radius
    b = self.position - forward * self.radius - right
    c = self.position - forward * self.radius + right
    # convert to tuples
    return [(a.x, a.y), (b.x, b.y), (c.x, c.y)]

def rotate(self, dt):
    self.rotation = self.rotation + (PLAYER_TURN_SPEED * dt)

def update(self, dt):
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
        rotate(dt*-1)
    if keys[pygame.K_d]:
        rotate(dt)