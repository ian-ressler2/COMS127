# Ian Ressler              9/22/25
# This code takes s, x, y, and t as parameters and creates a regular tridecagon

import turtle

def tridecagonTurtle(s, x, y, t):
    # Ian Ressler
    # 9-22-25
    # Places the pen and moves it into the desired shape
    t.penup()
    t.goto(x, y)
    t.pendown()
    angle = 360/13
    for i in range(13):
        t.forward(s)
        t.left(angle)


def main():
    s = int(input("Please input a length integer: "))
    x = int(input("Please enter an X coordinate: "))
    y = int(input("Please enter a Y coordinate: "))
    t = turtle.Turtle()
    screen = turtle.Screen()
    tridecagonTurtle(s, x, y, t)
    screen.exitonclick()

if __name__ == "__main__":
    main()