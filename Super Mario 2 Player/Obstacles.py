import pygame
import random
from Gifts import Gift, Mushroom
from Sounds import *


class obstacles(pygame.sprite.Sprite):
    def __init__(self, x, y , image_path = "pipe1.png"):
        super().__init__()
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect()

        self.world_x = x
        self.world_y = y

        self.screen_rect = self.rect.copy()


    def get_screen_rect(self, camera_x, zoom):

        screen_x = int((self.world_x - camera_x) * zoom)
        screen_y = int(self.world_y * zoom)
        return pygame.Rect(
            screen_x,
            screen_y,
            int(self.image.get_width() * zoom),
            int(self.image.get_height() * zoom),
        )

    def update(self, camera_x, zoom):

        self.screen_rect = self.get_screen_rect(camera_x, zoom)


class Pipe1(obstacles):
    def __init__(self, x, y,image_path = "pipe1.png"):
        super().__init__(x,y,image_path)


class Pipe2(obstacles):
    def __init__(self, x, y,image_path ="pipe2.png"):
        super().__init__(x, y,image_path)


class Pipe3(obstacles):
    def __init__(self, x, y,image_path ="pipe3.png"):
        super().__init__(x, y,image_path)


class Platform1(obstacles):
    def __init__(self, x, y,image_path ="platform1.png"):
        super().__init__(x, y,image_path)

class Platform2(obstacles):
    def __init__(self, x, y,image_path = "platform2.png"):
        super().__init__(x, y,image_path)

class Platform3(obstacles):
    def __init__(self, x, y,image_path = "platform3.png"):
        super().__init__(x, y,image_path)

class Platform4(obstacles):
    def __init__(self, x, y,image_path = "platform4.png"):
        super().__init__(x, y,image_path)

class Brick(obstacles):
    def __init__(self,x,y,image_path = "brick1.png"):
        super().__init__(x,y,image_path)

class Stair(obstacles):
    def __init__(self,x,y,image_path = "stair.png"):
        super().__init__(x,y,image_path)

class Box(obstacles):
    def __init__(self,x,y,image_path = "box.png"):
        super().__init__(x,y,image_path)

class Castle(obstacles):
    def __init__(self,x,y,image_path="castle.png"):
        super().__init__(x,y,image_path)



class QuestionBox(obstacles):
    def __init__(self, x, y, image_path="box.png"):
        super().__init__(x, y, image_path)
        self.hit = False
        self.gift_released = False

    def release_gift(self):
        if self.gift_released:
            return None

        self.gift_released = True
        self.image = pygame.image.load("box_used.png").convert_alpha()

        kind = random.choice(["coin", "mushroom"])
        if kind == "coin":
            return Gift(self.world_x + 8, self.world_y - 20)
        else:
            return Mushroom(self.world_x + 8, self.world_y - 20)
