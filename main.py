import turtle
import colorsys
import recorder

t = turtle.Turtle()
screen = turtle.Screen()

screen.bgcolor("black")
t.hideturtle()
t.speed(0)
t.width(4)
turtle.tracer(4)
recorder.start("rainbow_diamond_tunnel", every=1, zoom=1.1, center=(-1, 0))

hue = 0.5

for i in range(360):
    color = colorsys.hsv_to_rgb(hue, 1, 1)
    t.pencolor(color)

    t.forward(i * 2)
    t.right(59)
    t.forward(i)
    t.right(121)

    hue += 0.003

recorder.stop()
turtle.done()
