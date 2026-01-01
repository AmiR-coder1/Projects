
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

from Game_Logic import *
from Obstacles import *
from Player import *
from Enemy import *
from Gifts import *
from Map import *
from Sounds import *
import pygame
import os
pygame.mixer.init()
pygame.init()

# Screen
screen_width = 1200
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("AmiR's Mario - 2 Player Edition")

clock = pygame.time.Clock()



zoom = 2.5
camera_x = 0

map_img = pygame.image.load("map.png").convert()
world_width = map_img.get_width()
world_height = map_img.get_height()

map_scaled = pygame.transform.scale(
    map_img,
    (int(world_width * zoom), int(world_height * zoom))
)

GROUND_Y = world_height - 50


#Map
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



# Sprite Groups
enemies = pygame.sprite.Group()
pipes = pygame.sprite.Group()
platforms = pygame.sprite.Group()
gifts = pygame.sprite.Group()

# Player instances
mario1 = Mario(player_num=1, start_x=20)
mario2 = Mario(player_num=2, start_x=40)
players = pygame.sprite.Group(mario1, mario2)




# Remach
def reset_game():
    global win, game_over, camera_x
    win = False
    game_over = False
    camera_x = 0
    
    mario1.reset(start_x=20)
    mario2.reset(start_x=40)
    
    build_level(pipes, platforms, enemies)
    
    pygame.mixer.music.play(loops=-1)


# Controller Setup
pygame.joystick.init()
joysticks = []
font = pygame.font.SysFont(None, 50)

while len(joysticks) < 2:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.JOYDEVICEADDED:
            print("Game Pad is CONECTED.")

        if event.type == pygame.JOYDEVICEREMOVED:
            print("Game Pad is DISCONECTED.")


    joysticks = [pygame.joystick.Joystick(i) for i in range(pygame.joystick.get_count())]
    num_connected = len(joysticks)


    screen.fill((20, 20, 40))
    message = f"Waiting for 2 controllers... {num_connected} connected."
    text = font.render(message, True, (255, 255, 255))
    text_rect = text.get_rect(center=(screen_width / 2, screen_height / 2))
    screen.blit(text, text_rect)
    pygame.display.flip()

    clock.tick(20) 

print(f"{len(joysticks)} Contoller is Recognaiz. start GAMMING..")


# Initial Game Setup
reset_game()
running = True


# LOOP
while running:
    dt = clock.tick(60)

    move_list1 = [False, False, False]  # [jump, right, left]
    move_list2 = [False, False, False]


    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

        if event.type == pygame.JOYBUTTONDOWN:

            if event.instance_id == 1:
                if event.button == 0:  
                    move_list1[0] = True


            elif event.instance_id == 0:
                if event.button == 0:  
                    move_list2[0] = True


            if event.button == 9 and (game_over or win):
                reset_game()

    p1_moved_with_stick = False

    try:
        axis_x_p1 = joysticks[0].get_axis(0)
        if axis_x_p1 > 0.5:
            move_list1[1] = True
            p1_moved_with_stick = True

        elif axis_x_p1 < -0.5:
            move_list1[2] = True
            p1_moved_with_stick = True

    except pygame.error:
        pass
        
    if not p1_moved_with_stick:
        try:
            hat_p1 = joysticks[0].get_hat(0)
            if hat_p1[0] == 1:
                move_list1[1] = True

            elif hat_p1[0] == -1:
                move_list1[2] = True

        except pygame.error:
            pass


    p2_moved_with_stick = False
    try:
        axis_x_p2 = joysticks[1].get_axis(0)
        if axis_x_p2 > 0.5:
            move_list2[1] = True
            p2_moved_with_stick = True

        elif axis_x_p2 < -0.5:
            move_list2[2] = True
            p2_moved_with_stick = True

    except pygame.error:
        pass
    
    if not p2_moved_with_stick:
        try:
            hat_p2 = joysticks[1].get_hat(0)
            if hat_p2[0] == 1: move_list2[1] = True
            elif hat_p2[0] == -1: move_list2[2] = True

        except pygame.error:
            pass


    if not game_over and not win:

        mario1.update(move_list1)
        mario2.update(move_list2)
        

        for en in enemies:
            if en.is_visible_on_screen(camera_x, screen_width, zoom):
                en.update(pipes, platforms)

        for gift in gifts:
            if isinstance(gift, Mushroom):
                gift.update(pipes, platforms)
            else:
                gift.update()


        for mario in players:
            if not mario.is_active:
                continue

            for obj in pipes.sprites() + platforms.sprites():
                handle_collision_screen(mario, obj, camera_x, zoom)

            for en in enemies.copy():
                result = handle_mario_enemy_collision(mario, en, camera_x, zoom)

                if result == "stomp":
                    enemies.remove(en)
                    mario.velocity_y = -3
                    mario.score += 100

                elif result == "hit":
                    mario.take_hit()
                    break
                
            for gift in gifts.copy():

                if mario.get_screen_rect(camera_x, zoom).colliderect(gift.get_screen_rect(camera_x, zoom)):

                    if isinstance(gift, Mushroom):
                        mario.grow()

                    mario.score += 50
                    gifts.remove(gift)



    active_players = [p for p in players if p.is_active]

    if active_players:
        leading_player_x = max(p.world_x for p in active_players)
        half_screen_world = (screen_width / 2) / zoom
        camera_x = leading_player_x - half_screen_world

        if camera_x < 0:
            camera_x = 0

        max_camera_x = world_width - (screen_width / zoom)

        if camera_x > max_camera_x:
            camera_x = max_camera_x

    if any(p.world_x >= 3380 for p in players if p.is_active) and not win:
        win = True
        win_sound.play()
        pygame.mixer.music.stop()

    if all(not p.is_active for p in players) and not game_over and not win:
        game_over = True
        lose_sound.play()
        pygame.mixer.music.stop()


    screen.fill((0, 0, 0))
    screen.blit(map_scaled, (-int(camera_x * zoom), 0))

    all_obstacles = pipes.sprites() + platforms.sprites()

    for obj in all_obstacles:
        obj_rect = obj.get_screen_rect(camera_x, zoom)
        obj_img_scaled = pygame.transform.scale(obj.image, (obj_rect.width, obj_rect.height))
        screen.blit(obj_img_scaled, obj_rect.topleft)
        
    for en in enemies:
        en_rect = en.get_screen_rect(camera_x, zoom)
        en_img_scaled = pygame.transform.scale(en.image, (en_rect.width, en_rect.height))
        screen.blit(en_img_scaled, en_rect.topleft)

    for gift in gifts:
        g_rect = gift.get_screen_rect(camera_x, zoom)
        gift_img_scaled = pygame.transform.scale(gift.image, (g_rect.width, g_rect.height))
        screen.blit(gift_img_scaled, g_rect.topleft)

    for mario in players:
        if mario.is_active:
            m_rect = mario.get_screen_rect(camera_x, zoom)
            mario_img_scaled = pygame.transform.scale(mario.image, (int(mario.width * zoom), int(mario.height * zoom)))
            screen.blit(mario_img_scaled, m_rect.topleft)


    font = pygame.font.SysFont("chiller", 36)
    p1 = font.render("<Player1>", True, (0, 0, 0))

    p1_score_text = font.render(f"Score: {mario1.score}", True, (255, 255, 0))
    p1_lives_text = font.render(f"Lives: {mario1.lives}", True, (255, 0, 0))

    screen.blit(p1, (8, 10))
    screen.blit(p1_score_text, (20, 45))
    screen.blit(p1_lives_text, (20, 75))

    p2 = font.render(f"<Player2>", True, (0, 0, 0))
    p2_lives_text = font.render(f"Lives: {mario2.lives}", True, (255, 0, 0))

    p2_score_text = font.render(f"Score: {mario2.score}", True, (255, 255, 0))


    screen.blit(p2, (1050,10))
    screen.blit(p2_score_text, (1065,45))
    screen.blit(p2_lives_text, (1065,75))


    if game_over or win:
        font_large, font_small = pygame.font.SysFont(None, 100), pygame.font.SysFont(None, 40)
        message_text = "You Win!" if win else "GAME OVER"

        color = (255, 215, 0) if win else (0, 0, 0)
        main_msg = font_large.render(message_text, True, color)
        rematch_msg = font.render("Press START to Play Again", True, (255, 255, 255))

        font22 = pygame.font.SysFont(None, 30)

        if game_over:
            text_programmer = font.render("Powered by AmiR ",True,(0,0,0))
        
        else:
            text_programmer = font.render("Powered by AmiR",True,(255,215,0))


        main_rect = main_msg.get_rect(center=(screen_width / 2, screen_height / 2 - 30))
        rematch_rect = rematch_msg.get_rect(center=(screen_width / 2 , screen_height / 2 + 150))
        text2_rect = text_programmer.get_rect(center=(screen_width // 2, screen_height // 2 + 15))

        screen.blit(main_msg, main_rect)
        screen.blit(rematch_msg, rematch_rect)
        screen.blit(text_programmer, text2_rect)

    
    pygame.display.flip()

pygame.quit()
