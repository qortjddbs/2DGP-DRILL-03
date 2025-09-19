from pico2d import *
import math

CANVAS_WIDTH = 800
CANVAS_HEIGHT = 600

open_canvas(CANVAS_WIDTH, CANVAS_HEIGHT)

boy = load_image('character.png')
grass = load_image('grass.png')

def draw_scene(x, y):
    clear_canvas_now()
    grass.draw_now(CANVAS_WIDTH // 2, 30)
    boy.draw_now(x, y)
    delay(0.01)

def move_rectangle():
    # 사각형: 좌하(30,90) → 좌상(30,570) → 우상(770,570) → 우하(770,90) → 좌하
    x1, y1 = 30, 90
    x2, y2 = 30, 570
    x3, y3 = 770, 570
    x4, y4 = 770, 90
    # 좌하 → 좌상
    for y in range(y1, y2+1):
        draw_scene(x1, y)
    # 좌상 → 우상
    for x in range(x2, x3+1):
        draw_scene(x, y2)
    # 우상 → 우하
    for y in range(y3, y4-1, -1):
        draw_scene(x3, y)
    # 우하 → 좌하
    for x in range(x4, x1-1, -1):
        draw_scene(x, y4)

def move_triangle():
    # 삼각형: 좌하(30,90) → 우하(770,90) → 상중앙(400,570) → 좌하
    x1, y1 = 30, 90
    x2, y2 = 770, 90
    x3, y3 = 400, 570
    # 좌하 → 우하 (아래 변)
    for x in range(x1, x2+1):
        draw_scene(x, y1)
    # 우하 → 상중앙 (오른쪽 변)
    for t in range(0, 1_001):
        ratio = t / 1_000
        x = x2 + (x3 - x2) * ratio
        y = y2 + (y3 - y2) * ratio
        draw_scene(x, y)
    # 상중앙 → 좌하 (왼쪽 변)
    for t in range(0, 1_001):
        ratio = t / 1_000
        x = x3 + (x1 - x3) * ratio
        y = y3 + (y1 - y3) * ratio
        draw_scene(x, y)

def move_circle():
    # 원: 중심(400,330), 반지름 240
    cx, cy, r = 400, 330, 240
    for deg in range(0, 360):
        rad = math.radians(deg)
        x = cx + r * math.cos(rad)
        y = cy + r * math.sin(rad)
        draw_scene(x, y)

def main_loop():
    while True:
        move_rectangle()
        move_triangle()
        move_circle()

main_loop()
close_canvas()

