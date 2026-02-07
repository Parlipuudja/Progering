import turtle
import time
from turtle import *


setup(500, 500)
Screen()
turtle.speed(0)
showturtle()


#turtle.setheading(180)
#turtle.penup()

# https://www.geeksforgeeks.org/turtle-programming-python/

def turn():
    turtle.forward(100)
    turtle.right(60)


def square():
    turtle.fillcolor("red")
    turtle.begin_fill()
    for i in range(1, 5):
        turtle.forward(100)
        turtle.left(90)
    turtle.end_fill()
    turtle.forward(100)

listen()
onkey(turn, "r")
onkey(square, "e")

mainloop()