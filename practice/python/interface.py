import turtle
import math

t = turtle.Turtle()
t.shape("turtle")
t.color("navy", "skyblue")
t.pensize(3)
t.speed(5)

t.begin_fill()

def square():
    for _ in range(4):
        t.forward(50)
        t.left(90)

# square()

def polygon(n, length):
    for _ in range(n):
        angle = 360 / n
        t.forward(length)
        t.left(angle)

def polyline(n, length, angle):
    for _ in range(n):
        t.forward(length)
        t.left(angle)

# polygon(6, 100)
# t.penup()
# t.forward(200)

# t.pendown()
# polygon(7, 100)


def circle(radius):
    circum = 2 * math.pi * radius
    n = 50
    length = circum / n
    polygon(n, length)


def arc(radius, angle):
    circumference = 2 * math.pi * radius * angle / 360
    n = 30
    length = circumference / n
    step_angle = angle / n
    polyline(n, length, step_angle)

# arc(50, 180)
def make_snail():
    polygon(n=20, length=9)
    arc(radius=70, angle=70)
    circle(radius=10)

make_snail()

turtle.done()

