from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving Top')
    for x in range(800, 0, -20):
        draw_boy(x, 550)
    pass


def move_right():
    print('Moving Right')
    for y in range(50, 550, 20):
        draw_boy(800, y)
    pass


def move_bottom():
    print('Moving Bottom')
    for x in range (0, 800, 20):
        draw_boy(x, 50)
    pass


def move_left():
    print('Moving Left')
    for y in range (550, 50, -20):
        draw_boy(0, y)
    pass


def move_rectangle():
    print("move_rectangle")
    move_top()
    move_left()
    move_bottom()
    move_right()
    pass


def move_circle():
    print("move_circle")
    r = 200

    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)


def move_up():
    print("moving_up")
    for x in range(800, 400, -20):
        y = -(3/2)*x + 1250
        draw_boy(x, y)
    pass


def move_down():
    print("moving_down")
    for x in range(400, 0, -20):
        y = (3/2)*x + 50
        draw_boy(x, y)
    pass


def move_straight():
    print("moving_straight")
    for x in range(0, 800, 20):
        draw_boy(x, 50)
    pass


def move_triangle():
    print("move_triangle")
    move_up()
    move_down()
    move_straight()
    pass


while True:
    # move_rectangle()
    move_triangle()
    # move_circle()
    break

close_canvas()