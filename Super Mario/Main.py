
import pygame
from pygame.locals import (
    K_w,
    K_a,
    K_d,
    K_UP,
    K_RIGHT,
    K_LEFT,
    K_ESCAPE,
    K_SPACE,
    KEYDOWN,
    QUIT
)

from game_logic import *
from obstacles import *
from player import *
from enemy import *
from gifts import *
from map import *
from sounds import *
import pygame



pygame.init()
screen_width, screen_height = 1200, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Mario Collision Demo")
pressed_key = pygame.key.get_pressed()

clock = pygame.time.Clock()

zoom = 2.5
camera_x = 0

map_img = pygame.image.load("map.png").convert()
world_width, world_height = map_img.get_width(), map_img.get_height()


map_scaled = pygame.transform.scale(
    map_img,
    (int(world_width * zoom), int(world_height * zoom))
)


GROUND_Y = world_height - 50  

def build_level(Pipes, platforms, enemies):


    # Question boxes
    add_question_box(platforms, 256, 144)
    add_question_box(platforms, 336, 144)
    add_question_box(platforms, 1248, 144)
    add_question_box(platforms, 1744, 80)

    # Boxes
    add_box(platforms, 256, 144)
    add_box(platforms, 368, 144)
    add_box(platforms, 352, 80)
    add_box(platforms, 1505, 80)
    add_box(platforms, 1696, 144)
    add_box(platforms, 1744, 144)
    add_box(platforms, 1792, 144)
    add_box(platforms, 2064, 80)
    add_box(platforms, 2080, 80)
    add_box(platforms, 2720, 144)

    # Enemies
    add_enemy(enemies, 352, 192)
    add_enemy(enemies, 640, 192)
    add_enemy(enemies, 816, 192)
    add_enemy(enemies, 840, 192)
    add_enemy(enemies, 1280, 64)
    add_enemy(enemies, 1312, 64)
    add_enemy(enemies, 1552, 192)
    add_enemy(enemies, 1578, 192)
    add_enemy(enemies, 1825, 192)
    add_enemy(enemies, 1848, 192)
    add_enemy(enemies, 1986, 192)
    add_enemy(enemies, 2010, 192)
    add_enemy(enemies, 2050, 192)
    add_enemy(enemies, 2078, 192)
    add_enemy(enemies, 2785, 192)
    add_enemy(enemies, 2808, 192)

    # Pipes
    add_pipe1(Pipes, 448, 176)
    add_pipe2(Pipes, 608, 158)
    add_pipe3(Pipes, 734, 144)
    add_pipe3(Pipes, 913, 144)
    add_pipe1(Pipes, 2608, 176)
    add_pipe1(Pipes, 2864, 176)

    # Platforms
    add_platform1(platforms, 0, 208)
    add_platform2(platforms, 1136, 208)
    add_platform3(platforms, 1424, 208)
    add_platform4(platforms, 2480, 208)

    # Bricks
    add_brick1(platforms, 320, 144)
    add_brick1(platforms, 352, 144)
    add_brick1(platforms, 384, 144)
    add_brick1(platforms, 1232, 144)
    add_brick1(platforms, 1264, 144)
    add_brick1(platforms, 1504, 144)
    add_brick1(platforms, 1888, 144)
    add_brick1(platforms, 2736, 144)
    add_brick1(platforms, 1280, 80)
    add_brick1(platforms, 1296, 80)
    add_brick1(platforms, 1312, 80)
    add_brick1(platforms, 1328, 80)
    add_brick1(platforms, 1344, 80)
    add_brick1(platforms, 1360, 80)
    add_brick1(platforms, 1376, 80)
    add_brick1(platforms, 1392, 80)
    add_brick1(platforms, 1456, 80)
    add_brick1(platforms, 1472, 80)
    add_brick1(platforms, 1488, 80)
    add_brick1(platforms, 1600, 144)
    add_brick1(platforms, 1616, 144)
    add_brick1(platforms, 1616, 144)
    add_brick1(platforms, 1936, 80)
    add_brick1(platforms, 1952, 80)
    add_brick1(platforms, 1968, 80)
    add_brick1(platforms, 2048, 80)
    add_brick1(platforms, 2096, 80)
    add_brick1(platforms, 2064, 144)
    add_brick1(platforms, 2080, 144)
    add_brick1(platforms, 2688, 144)
    add_brick1(platforms, 2704, 144)

    # Stairs
    add_stair(platforms, 2145, 192)
    add_stair(platforms, 2161, 192)
    add_stair(platforms, 2177, 192)
    add_stair(platforms, 2193, 192)
    add_stair(platforms, 2161, 176)
    add_stair(platforms, 2177, 176)
    add_stair(platforms, 2193, 176)
    add_stair(platforms, 2177, 160)
    add_stair(platforms, 2193, 160)
    add_stair(platforms, 2193, 144)

    add_stair(platforms, 2240, 192)
    add_stair(platforms, 2256, 192)
    add_stair(platforms, 2272, 192)
    add_stair(platforms, 2288, 192)
    add_stair(platforms, 2240, 176)
    add_stair(platforms, 2256, 176)
    add_stair(platforms, 2272, 176)
    add_stair(platforms, 2240, 160)
    add_stair(platforms, 2256, 160)
    add_stair(platforms, 2240, 144)

    add_stair(platforms, 2368, 192)
    add_stair(platforms, 2384, 192)
    add_stair(platforms, 2400, 192)
    add_stair(platforms, 2416, 192)
    add_stair(platforms, 2432, 192)
    add_stair(platforms, 2384, 176)
    add_stair(platforms, 2400, 176)
    add_stair(platforms, 2416, 176)
    add_stair(platforms, 2432, 176)
    add_stair(platforms, 2400, 160)
    add_stair(platforms, 2416, 160)
    add_stair(platforms, 2432, 160)
    add_stair(platforms, 2416, 144)
    add_stair(platforms, 2432, 144)

    add_stair(platforms, 2480, 192)
    add_stair(platforms, 2496, 192)
    add_stair(platforms, 2512, 192)
    add_stair(platforms, 2528, 192)
    add_stair(platforms, 2480, 176)
    add_stair(platforms, 2496, 176)
    add_stair(platforms, 2512, 176)
    add_stair(platforms, 2480, 160)
    add_stair(platforms, 2496, 160)
    add_stair(platforms, 2480, 144)

    add_stair(platforms, 2914, 192)
    add_stair(platforms, 2930, 192)
    add_stair(platforms, 2946, 192)
    add_stair(platforms, 2962, 192)
    add_stair(platforms, 2978, 192)
    add_stair(platforms, 2994, 192)
    add_stair(platforms, 3010, 192)
    add_stair(platforms, 3026, 192)
    add_stair(platforms, 3042, 192)
    add_stair(platforms, 2930, 176)
    add_stair(platforms, 2946, 176)
    add_stair(platforms, 2962, 176)
    add_stair(platforms, 2978, 176)
    add_stair(platforms, 2994, 176)
    add_stair(platforms, 3010, 176)
    add_stair(platforms, 3026, 176)
    add_stair(platforms, 3042, 176)
    add_stair(platforms, 2946, 160)
    add_stair(platforms, 2962, 160)
    add_stair(platforms, 2978, 160)
    add_stair(platforms, 2994, 160)
    add_stair(platforms, 3010, 160)
    add_stair(platforms, 3026, 160)
    add_stair(platforms, 3042, 160)
    add_stair(platforms, 2962, 144)
    add_stair(platforms, 2978, 144)
    add_stair(platforms, 2994, 144)
    add_stair(platforms, 3010, 144)
    add_stair(platforms, 3026, 144)
    add_stair(platforms, 3042, 144)
    add_stair(platforms, 2978, 128)
    add_stair(platforms, 2994, 128)
    add_stair(platforms, 3010, 128)
    add_stair(platforms, 3026, 128)
    add_stair(platforms, 3042, 128)
    add_stair(platforms, 2994, 112)
    add_stair(platforms, 3010, 112)
    add_stair(platforms, 3026, 112)
    add_stair(platforms, 3042, 112)
    add_stair(platforms, 3010, 96)
    add_stair(platforms, 3026, 96)
    add_stair(platforms, 3042, 96)
    add_stair(platforms, 3026, 80)
    add_stair(platforms, 3042, 80)

    # Castle
    add_castle(platforms, 3232, 130)


enemies = pygame.sprite.Group()
Pipes = pygame.sprite.Group()
platforms = pygame.sprite.Group()

mario = Mario()
gifts = pygame.sprite.Group()

all_sprites = pygame.sprite.Group()
all_sprites.add(mario)

build_level(Pipes, platforms, enemies)

win = False
game_over = False
running = True

while running:
    dt = clock.tick(60) 

    for event in pygame.event.get():
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False
        
        elif event.type == QUIT:
            running = False
    pressed_key = pygame.key.get_pressed()

    if mario.world_y >= screen_height / zoom:
        game_over = True

    if not game_over:
        mario.update(pressed_key)

    half_screen_world = (screen_width / 2) / zoom
    camera_x = mario.world_x - half_screen_world

    if camera_x < 0:
        camera_x = 0
    max_camera_x = world_width - (screen_width / zoom)
    if camera_x > max_camera_x:
        camera_x = max_camera_x

    if mario.world_x >= 3220:
        win = True



    for pipe in Pipes:
        pipe.update(camera_x, zoom)


    for pipe in Pipes:
        handle_collision_screen(mario, pipe, camera_x, zoom, gifts)


    for platform in platforms:
        handle_collision_screen(mario, platform, camera_x, zoom, gifts)


    screen.fill((0, 0, 0))


    map_x_on_screen = -int(camera_x * zoom)
    screen.blit(map_scaled, (map_x_on_screen, 0))


    for en in enemies.copy():
        if en.is_visible_on_screen(camera_x, screen_width, zoom):
            en.update(Pipes, platforms)

        result = handle_mario_enemy_collision(mario, en, camera_x, zoom)

        if result == "stomp":
            enemies.remove(en)
            mario.velocity_y = -5
            mario.score += 100

            break  

        elif result == "hit":
            died = mario.take_hit()
            if died:
                game_over = True
            break


        en_rect = en.get_screen_rect(camera_x, zoom)
        en_img_scaled = pygame.transform.scale(
            en.image,
            (int(en.width * zoom), int(en.height * zoom))
        )
        screen.blit(en_img_scaled, (en_rect.x, en_rect.y))



    for pipe in Pipes:
        p_rect = pipe.get_screen_rect(camera_x, zoom)
        pipe_img_scaled = pygame.transform.scale(
            pipe.image,
            (int(pipe.image.get_width() * zoom ), int(pipe.image.get_height() * zoom ))
        )
        screen.blit(pipe_img_scaled, (p_rect.x, p_rect.y))


    for gift in gifts:
        if isinstance(gift, Mushroom):
            gift.update(Pipes, platforms)
        else:
            gift.update()


    for gift in gifts.copy():
        m_rect = mario.get_screen_rect(camera_x, zoom)
        g_rect = gift.get_screen_rect(camera_x, zoom)

        if m_rect.colliderect(g_rect):
            if isinstance(gift, Mushroom):
                mario.grow()
                mario.score += 50
            elif isinstance(gift, Gift):  # سکه
                mario.score += 10
                print("🪙 Coin collected!")
            gifts.remove(gift)



    for gift in gifts:
        g_rect = gift.get_screen_rect(camera_x, zoom)
        gift_img_scaled = pygame.transform.scale(
            gift.image,
            (int(gift.image.get_width() * zoom), int(gift.image.get_height() * zoom))
        )
        screen.blit(gift_img_scaled, (g_rect.x, g_rect.y))



    for platform in platforms:
        pl_rect = platform.get_screen_rect(camera_x, zoom)
        platform_img_scaled = pygame.transform.scale(
            platform.image,
            (int(platform.image.get_width() * zoom ), int(platform.image.get_height() * zoom ))
        )
        screen.blit(platform_img_scaled, (pl_rect.x, pl_rect.y))


    m_rect = mario.get_screen_rect(camera_x, zoom)
    mario_img_scaled = pygame.transform.scale(
        mario.image,
        (int(mario.width * zoom ), int(mario.height * zoom ))
    )
    screen.blit(mario_img_scaled, (m_rect.x, m_rect.y))

    font = pygame.font.SysFont(None, 32)
    score_text = font.render(f"Score: {mario.score}", True, (255, 255, 0))
    lives_text = font.render(f"Lives: {mario.lives}", True, (255, 0, 0))
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 40))


    if game_over:
        lose_sound.play()
        pygame.mixer.music.stop()

        font = pygame.font.SysFont(None, 100)
        font2 = pygame.font.SysFont(None, 30)
        text = font.render("GAME OVER ", True, (0, 0, 0))
        text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2))
        screen.blit(text, text_rect)
        text2 = font2.render("Power by AmiR",True,(0,0,0))
        text2_rect = text2.get_rect(center=(screen_width // 2 +5, screen_height // 2+35))
        screen.blit(text2, text2_rect)


    if win:
        win_sound.play()
        pygame.mixer.music.stop()

        font11 = pygame.font.SysFont(None, 100)
        font22 = pygame.font.SysFont(None, 30)

        text_win = font11.render("You Win!",True,(255,215,0))
        text_programmer = font22.render("Power by AmiR",True,(255,215,0))
        text_rect = text_win.get_rect(center=(screen_width // 2, screen_height // 2))
        text2_rect = text_programmer.get_rect(center=(screen_width // 2 +5, screen_height // 2+35))

        screen.blit(text_win,text_rect)
        screen.blit(text_programmer, text2_rect)

    pygame.display.flip()

pygame.quit()
