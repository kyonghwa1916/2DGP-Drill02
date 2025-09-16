from pico2d import *
import math

def square_move():
    x = 0
    while (x < 780):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, 90)
        x = x + 2
        delay(0.01)
    y = 90
    while (y < 570):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(780, y)
        y = y + 2
        delay(0.01)
    x = 780
    while (x > 20):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, 570)
        x = x - 2
        delay(0.01)
    while y > 90:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(20, y)
        y = y - 2
        delay(0.01)

def circle_move():
    x = 400
    y = 300
    r = 200
    angle = math.pi*2
    while angle > 0:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x + math.cos(angle)*r, y + math.sin(angle)*r)
        angle = angle - math.pi*2/360
        delay(0.01)

open_canvas()
grass = load_image('grass.png')
character = load_image('character.png')
while True:
    square_move()
    circle_move()

close_canvas()
