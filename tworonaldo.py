from pygame import *
from random import random, randint
from time import time as timer

FPS = 60
game = True

win_width = 700
win_height = 500
window = display.set_mode(
    (win_width, win_height)
)
display.set_caption('football?')
background = transform.scale(
    image.load('fied.png'),
    (win_width, win_height)
    )

font.init()
font = font.Font(None, 70)
win = font.render('menang bang', True, (255, 255, 0))
lose = font.render('kalah bang', True, (255, 0, 0))

clock = time.Clock()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, player_width, player_height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (player_width, player_height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.y = player_y
        self.rect.x = player_x
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_s] and self.rect.y<370:
            self.rect.y += self.speed
        if keys[K_w] and self.rect.y>5:
            self.rect.y -= self.speed

class Player2(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_DOWN] and self.rect.y<370:
            self.rect.y += self.speed
        if keys[K_UP] and self.rect.y>5:
            self.rect.y -= self.speed

speed_x = 9
speed_y = 3

player = Player('ronal.png', 0, 200, 10, 130, 130)
player2 = Player2('mesi.png', 585, 200, 10, 130, 130)
ball = GameSprite('bal.png', 250, 250, 4, 30, 30)
finish = False

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish != True:
        number = randint(1, 2)
        if number == 2:
            speed_y += -0.5
        speed_y += 0.1
        window.blit(background, (0, 0))
        if ball.rect.x < 0:
            window.blit(lose, (250, 350))
            finish = True
        if ball.rect.x > 670:
            window.blit(win, (250, 350))
            finish = True
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        if ball.rect.y > win_height-30 or ball.rect.y < 0:
            speed_y *= -1
        if sprite.collide_rect(player, ball) or sprite.collide_rect(player2, ball):
            speed_x *= -1
        player.reset()
        player.update()
        player2.reset()
        player2.update()
        ball.reset()
        ball.update()
    display.update()
    clock.tick(FPS)