import pygame
from Sounds import *
from pygame.locals import (
    K_w,
    K_a,
    K_d,
    K_UP,
    K_RIGHT,
    K_LEFT,
    K_SPACE,
)

zoom = 2.5
screen_height = 600

# Mario class and functions
class Mario(pygame.sprite.Sprite):
    def __init__(self, player_num, start_x=20):
        super().__init__()
        self.player_num = player_num
        
        if self.player_num == 1:
            path_right = "mario.png"
            path_left = "mario_Back.png"
            path_up = "mario_Up.png"

        else:
            path_right = "mario1.png"
            path_left = "mario_Back1.png"
            path_up = "mario_Up1.png"

        self.image_idle = pygame.image.load(path_right).convert_alpha()
        self.image_right = pygame.image.load(path_right).convert_alpha()
        self.image_left = pygame.image.load(path_left).convert_alpha()
        self.image_jump = pygame.image.load(path_up).convert_alpha()

        self.original_surf = self.image_idle 
        self.image = self.image_idle 

        
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.gravity = 0.2
        self.jump_requested = False

        self.world_x = start_x
        self.world_y = 0
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = True
        self.is_big = False
        self.lives = 3
        self.score = 0
        self.is_active = True 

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

            self.width = self.original_surf.get_width() * 1.5
            self.height = self.original_surf.get_height() * 1.5

    def take_hit(self):
        if self.is_big:
            self.is_big = False
            self.width = self.original_surf.get_width()
            self.height = self.original_surf.get_height()
        else:
            self.lives -= 1
            if self.lives <= 0:
                self.is_active = False 


    def update(self, move_list):
        if not self.is_active:
            self.velocity_x = 0
            return

        if move_list[0]:
            self.jump_requested = True

        self.velocity_x = 0
        if move_list[1]: 
            self.velocity_x = 2

        if move_list[2]: 
            self.velocity_x = -2

        if self.jump_requested and self.on_ground:
            self.velocity_y = -6
            jump_sound.play()
            self.on_ground = False
            self.jump_requested = False 

        if self.world_x < 0:
            self.world_x = 0

        if move_list[2]: 
            self.image = self.image_left

        elif move_list[1]: 
            self.image = self.image_right

        elif not self.on_ground:
             self.image = self.image_jump

        else:
             self.image = self.image_idle

        self.velocity_y += self.gravity
        self.world_x += self.velocity_x
        self.world_y += self.velocity_y

        if self.world_y >= screen_height / zoom:
            self.lives = 0
            self.is_active = False


    def reset(self, start_x):
        self.world_x = start_x
        self.world_y = 0
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = True
        self.is_big = False
        self.lives = 1
        self.score = 0
        self.is_active = True
        self.width = self.original_surf.get_width()
        self.height = self.original_surf.get_height()


