from pico2d import *
import random

running = True

World_h = 600
World_w = 800

class Grass:
    def __init__(self):
        self.image=load_image('grass.png')
    def draw(self):
        self.image.draw(400, 30)
    def update(self):
        pass

class Boy:
    def __init__(self):
        self.x, self.y = random.randint(100, 700), 90
        self.frame = random.randint(0, 7)
        self.dir = 0
        self.image = load_image('animation_sheet.png')
        self.updir = 0
    def update(self):
        self.frame = (self.frame + 1) % 8
        self.x += 5
    def draw(self):
        if self.dir == 1:
            self.image.clip_draw(self.frame * 100, 100, 100, 100, self.x, self.y)
        elif self.dir == -1:
            self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, self.y)
        else:
            self.image.clip_draw(self.frame * 100, 100, 100, 100, self.x, self.y)

class Zombie:
    def __init__(self):
        self.x, self.y=100,170
        self.frame = 0
        self.image = load_image('zombie_run_animation.png')
    def update(self):
        self.frame = (self.frame + 1) % 10
        self.x+=5
    def draw(self):
        frame_width=self.image.w//10
        frame_height=self.image.h
        self.image.clip_draw(self.frame*frame_width, 0, frame_width, frame_height,
                             self.x, self.y, frame_width//2, frame_height//2)
    pass

class Ball:
    def __init__(self):
        self.x, self.y, self.speed = random.randint(100, 700), 599, random.randint(1, 10)
        self.image1 = load_image('ball21X21.png')
        self.image2 = load_image('ball41X41.png')
        self.sizetype = random.randint(1, 2)
    def update(self):
        if self.y > 60:
            self.y -= self.speed
    def draw(self):
        if self.sizetype == 1:
            self.image1.draw(self.x, self.y)
        else:
            self.image2.draw(self.x, self.y)

def reset_world():
    global running
    global  world, balls
    world = []
    running = True
    grass=Grass()
    boy = Boy()
    zombie = Zombie()
    balls = [Ball() for i in range(20)]
    world.append(grass)
    world.append(boy)
    world.append(zombie)

def update_world():
    for game_object in world:
        game_object.update()
    for ball in balls:
        ball.update()
    pass

def render_world():
    clear_canvas()
    for game_object in world:
        game_object.draw()
    for ball in balls:
        ball.draw()
    update_canvas()

open_canvas(World_w, World_h)


reset_world()

while running:
    update_world()
    render_world()
    delay(0.05)

close_canvas()

