from enemy import Enemy
import pygame

class Mushroom(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.image.load("mushroom.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.velocity_x = 1.2
        self.velocity_y = -3  
        self.rising = True

    def update(self, pipes, platforms):
        if self.rising:
            self.world_y += self.velocity_y
            self.velocity_y += self.gravity
            if self.velocity_y >= 0:
                self.rising = False
            return

        super().update(pipes, platforms)  


class Gift(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("coin.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.world_x = x
        self.world_y = y
        self.velocity_y = -3
        self.gravity = 0.1
        self.life_time = 30 

    def update(self):
        self.velocity_y += self.gravity
        self.world_y += self.velocity_y
        self.life_time -= 1
        if self.life_time <= 0:
            self.kill()  

    def get_screen_rect(self, camera_x, zoom):
        screen_x = int((self.world_x - camera_x) * zoom)
        screen_y = int(self.world_y * zoom)
        return pygame.Rect(screen_x, screen_y, int(self.image.get_width() * zoom), int(self.image.get_height() * zoom))


