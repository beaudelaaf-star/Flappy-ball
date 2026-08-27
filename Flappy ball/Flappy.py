import pgzrun
from random import randint

TITTLE = 'Flappy ball'
WIDTH = 900
HEIGHT = 600

R = randint(0,225)
G = randint(0,255)
B = randint(0,225)

CLR = R,G,B
GRAVITY = 2000.0 #Pixels per second

class Ball:
    def __init__(self, initial_x, initial_y):
        self.x = initial_x
        self.y = initial_y
        self.vx = 200
        self.vy = 0
        self.radius = 50
    def draw(self):
        pos = (self.x, self.y)
        screen.draw.filled_circle(pos, self.radius, CLR)

ball = Ball(50, 150)

def draw():
    screen.clear()
    ball.draw()

pgzrun.go()        
