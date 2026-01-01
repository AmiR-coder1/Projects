
from Obstacles import (
    Pipe1, Pipe2, Pipe3,
    Platform1, Platform2, Platform3, Platform4,
    Brick, Stair,
    QuestionBox, Box, Castle
)
from Enemy import Enemy

def add_pipe1(Pipes, x, y):
    pipe = Pipe1(x, y)
    Pipes.add(pipe)

def add_pipe2(Pipes, x, y):
    pipe = Pipe2(x, y)
    Pipes.add(pipe)

def add_pipe3(Pipes, x, y):
    pipe = Pipe3(x, y)
    Pipes.add(pipe)

def add_platform1(platforms, x, y):
    platforms.add(Platform1(x, y))

def add_platform2(platforms, x, y):
    platforms.add(Platform2(x, y))

def add_platform3(platforms, x, y):
    platforms.add(Platform3(x, y))

def add_platform4(platforms, x, y):
    platforms.add(Platform4(x, y))

def add_brick1(platforms, x, y):
    platforms.add(Brick(x, y))

def add_stair(platforms, x, y):
    platforms.add(Stair(x, y))

def add_enemy(enemies, x, y):
    enemies.add(Enemy(x, y))

def add_question_box(platforms, x, y):
    platforms.add(QuestionBox(x, y))

def add_box(platforms, x, y):
    platforms.add(Box(x, y))

def add_castle(platforms, x, y):
    platforms.add(Castle(x, y))


