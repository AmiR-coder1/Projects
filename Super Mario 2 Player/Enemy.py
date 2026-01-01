import pygame

# Enemy's Class
class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("enemy1.png").convert_alpha()
        self.width = self.image.get_width()
        self.height = self.image.get_height()

        self.world_x = x
        self.world_y = y
        self.velocity_x = -0.65 
        self.velocity_y = 0
        self.gravity = 0.2
        self.on_ground = False

    def get_screen_rect(self, camera_x, zoom):
        screen_x = int((self.world_x - camera_x) * zoom)
        screen_y = int(self.world_y * zoom)
        return pygame.Rect(screen_x, screen_y,
                           int(self.width * zoom), int(self.height * zoom))

    def is_visible_on_screen(self, camera_x, screen_width, zoom):
        screen_x = (self.world_x - camera_x) * zoom
        return -self.width * zoom < screen_x < screen_width + self.width * zoom

    def handle_collision(self, obj):
        enemy_rect = pygame.Rect(self.world_x, self.world_y, self.width, self.height)
        obj_rect = pygame.Rect(obj.world_x, obj.world_y, obj.image.get_width(), obj.image.get_height())

        if not enemy_rect.colliderect(obj_rect):
            return

        dx = (enemy_rect.centerx - obj_rect.centerx)
        dy = (enemy_rect.centery - obj_rect.centery)
        combined_half_widths = (enemy_rect.width + obj_rect.width) // 2
        combined_half_heights = (enemy_rect.height + obj_rect.height) // 2

        overlap_x = combined_half_widths - abs(dx)
        overlap_y = combined_half_heights - abs(dy)

        if overlap_x < overlap_y:
            if dx > 0:  
                self.world_x = obj.world_x + obj.image.get_width()
            else:
                self.world_x = obj.world_x - self.width
            self.velocity_x *= -1

        else:
            if dy > 0:
                self.world_y = obj.world_y + obj.image.get_height()
                self.velocity_y = 0
            else:
                self.world_y = obj.world_y - self.height
                self.velocity_y = 0
                self.on_ground = True


    def update(self, pipes, platforms):
        self.velocity_y += self.gravity

        self.world_x += self.velocity_x
        self.world_y += self.velocity_y

        self.on_ground = False
        for obj in pipes.sprites() + platforms.sprites():
            self.handle_collision(obj)
