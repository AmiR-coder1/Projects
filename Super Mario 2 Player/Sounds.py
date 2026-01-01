import pygame
pygame.mixer.init()

pygame.mixer.music.load("Background.mp3")
pygame.mixer.music.play(loops=-1)

jump_sound = pygame.mixer.Sound("jump.mp3")
win_sound = pygame.mixer.Sound("win.mp3")
lose_sound = pygame.mixer.Sound("lose.mp3")
