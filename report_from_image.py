from pico2d import *
import math

def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

# Canvas 크기 설정
CANVAS_WIDTH = 800
CANVAS_HEIGHT = 600

open_canvas(CANVAS_WIDTH, CANVAS_HEIGHT)

# 이미지 로드
character = load_image('character.png')
grass = load_image('grass.png')

def draw_scene(x, y):
    clear_canvas_now()
    grass.draw_now(400, 30)  # 잔디는 아래쪽에 고정
    character.draw_now(x, y)
    delay(0.01)

def move_rectangle():
    print('Moving in Rectangle Pattern')

    # 시작 위치: 좌측 하단 (400, 90)에서 시작
    x, y = 400, 90

    # 상단으로 이동
    for y in range(90, 550):
        draw_scene(x, y)
        handle_events()

    # 우측으로 이동
    for x in range(400, 780):
        draw_scene(x, y)
        handle_events()

    # 하단으로 이동
    for y in range(550, 90, -1):
        draw_scene(x, y)
        handle_events()

    # 좌측으로 이동
    for x in range(780, 400, -1):
        draw_scene(x, y)
        handle_events()

def move_circle():
    print('Moving in Circle Pattern')

    # 원의 중심점과 반지름
    center_x, center_y = 400, 300
    radius = 200

    # 원 운동
    for deg in range(0, 360, 1):
        radian = math.radians(deg)
        x = center_x + radius * math.cos(radian)
        y = center_y + radius * math.sin(radian) + 90  # 잔디 위로 올리기 위해 90 추가
        draw_scene(x, y)
        handle_events()

running = True

def main_loop():
    global running
    while running:
        move_rectangle()  # 사각 운동
        move_circle()     # 원 운동

main_loop()
close_canvas()
