from pygame import *
from random import randint

HEIGHT, WEIGHT = 700, 1400
RED = (255, 0, 0)
window = display.set_mode((WEIGHT, HEIGHT))


class GameSprite(sprite.Sprite):
   def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
       sprite.Sprite.__init__(self)
 
       self.image = transform.scale(image.load(player_image), (size_x, size_y))
       self.speed = player_speed
 
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y

   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_right(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 700-150:
            self.rect.y += self.speed

    def update_left(self):
        print(self.rect.y)
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 700-150:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y, 3)
        self.speed_x = 5 * (-1)^randint(1, 2)
        self.speed_y = 5 * (-1)^randint(1, 2)

    def update(self, rect1, rect2):
        global game
        self.rect.y += self.speed_y
        self.rect.x += self.speed_x
        if self.rect.y > 700-100 or self.rect.y < 0:
            self.speed_y *= -1
        if self.rect.colliderect(rect1) or self.rect.colliderect(rect2):
            self.speed_x *= -1
        if self.rect.x < 0 or self.rect.x > 1400-100:
            game = False


Time = time.Clock()
FPS = 60

img_ball = 'ball.png'
img_roket = 'roket.png'

roket_right = Player(img_roket, 1350, 300, 70, 150, 5)
roket_left = Player(img_roket, 5, 300, 50, 150, 5)

voleyball = Ball(img_ball, 350, 200, 100, 100)

game = True
while game:
    window.fill(RED)
    for e in event.get():
       if e.type == QUIT:
           game = False

    roket_right.update_right()
    roket_left.update_left()
    voleyball.update(roket_right.rect, roket_left.rect)

    roket_right.reset()
    roket_left.reset()
    voleyball.reset()

    display.update()
    Time.tick(FPS)

    
