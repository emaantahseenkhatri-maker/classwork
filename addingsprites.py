import pygame
import random

pygame.init()

SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

PURPLE = pygame.Color('purple')
LIGHT_PURPLE = pygame.Color('lightblue')
DARK_PURPLE = pygame.Color('darkblue')

LIGHT_BLUE = pygame.Color('purple')
CORAL = pygame.Color('coral')
WHITE = pygame.Color('white')
ORANGE = pygame.Color('orange')

class Sprite(pygame.sprite.Sprite):
  
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

    def update(self):
       self.rect.move_ip(self.velocity)
       boundary_hit = False
       if self.rect.left < 0 or self.rect.right > 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
       if self.rect.top < 0 or self.rect.bottom > 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

       if boundary_hit:
          pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT,))
          pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT, ))

    def change_color(self):
      self .image.fill(random.choice([LIGHT_BLUE, CORAL, WHITE, ORANGE])) 


def change_background_color():
        global bg_color
        bg_color = random.choice([LIGHT_PURPLE,PURPLE, DARK_PURPLE, ])

all_spriteslist = pygame.sprite.Group()
sp1 =Sprite(WHITE, 20, 30)
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
all_spriteslist.add(sp1)

Screen = pygame.display.set_mode([500, 400])
pygame.display.set_caption(" Boundary Sprite")
bg_color = LIGHT_PURPLE
Screen.fill(bg_color)
exit =False
clock = pygame.time.Clock()
while not exit:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit = True
            elif event.type == SPRITE_COLOR_CHANGE_EVENT:
                sp1.change_color()
            elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
                change_background_color()

        all_spriteslist.update()
        Screen.fill(bg_color)
        all_spriteslist.draw(Screen)
        pygame.display.flip()
        clock.tick(240)

pygame.quit()