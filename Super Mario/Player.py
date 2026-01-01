import pygame
from sounds import *
from pygame.locals import (
    K_w,
    K_a,
    K_d,
    K_UP,
    K_RIGHT,
    K_LEFT,
    K_SPACE,
)

class Mario(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.surf = pygame.image.load("mario.png").convert_alpha()
        self.image = self.surf   #Do Check
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.velocity_y = 0
        self.gravity = 0.2


        self.world_x = 0
        self.world_y = 0
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = True
        self.is_big = False
        self.lives = 3
        self.score = 0


    def get_screen_rect(self, camera_x, zoom):

        screen_x = int((self.world_x - camera_x) * zoom)
        screen_y = int(self.world_y * zoom)
        return pygame.Rect(
            screen_x,
            screen_y,
            int(self.width * zoom),
            int(self.height * zoom),
        )


    def grow(self):
        if not self.is_big:
            self.is_big = True
            self.image = pygame.transform.scale(self.image, (self.width * 2, self.height * 2))
            self.width *= 1.5
            self.height *= 1.5


    def take_hit(self):
        if self.is_big:
          
            self.is_big = False
            self.image = pygame.image.load("mario.png").convert_alpha()
            self.width = self.image.get_width()
            self.height = self.image.get_height()

        else:
        
            self.lives -= 1
            print(f"💔 Mario lost a life! Lives left: {self.lives}")



    def update(self, keys_pressed):
        self.velocity_x = 0

        if keys_pressed[K_RIGHT] or keys_pressed[K_d]:
            self.velocity_x = 2

        if keys_pressed[K_LEFT] or keys_pressed[K_a]:
            self.velocity_x = -2


        if (keys_pressed[K_SPACE] or keys_pressed[K_UP] or keys_pressed[K_w]) and self.on_ground:
            self.velocity_y = -6
            jump_sound.play()
            self.on_ground = False


        if self.world_x < 0:
            self.world_x = 0

        if keys_pressed[K_LEFT] and self.on_ground:
            self.image = pygame.image.load("mario_Back.png").convert_alpha()
        elif keys_pressed[K_RIGHT] and self.on_ground:
            self.image = pygame.image.load("mario.png").convert_alpha()
        elif keys_pressed[K_UP]:
            self.image = pygame.image.load("mario_Up.png").convert_alpha()


        self.velocity_y += self.gravity


        self.world_x += self.velocity_x
        self.world_y += self.velocity_y

