# Ian Ressler 10/1/2025
# This function takes the function from before and makes it draw 3 tridecagons

import turtle




def tridecagonTurtle(s, x, y, t):
    t.penup()
    t.goto(x, y)
    t.pendown()
    angle = 360/13
    for i in range(13):
        t.forward(s)
        t.left(angle)


def drawMultipleTridecagons(s, x, y, nr, sr, t):
    for i in range(nr):
        xnew = x + (i*sr)
        tridecagonTurtle(s, xnew, y, t)





def main():
    s = int(input("Enter the side length of the tridecagon: "))
    x = int(input("Enter the starting x-coordinate: "))
    y = int(input("Enter the starting y-coordinate: "))
    nr = int(input("Enter the number of tridecagons to draw: "))
    sr = int(input("Enter the spacing between tridecagons: "))

    screen = turtle.Screen()
    t = turtle.Turtle()

    drawMultipleTridecagons(s, x, y, nr, sr, t)

    screen.exitonclick()





if __name__ == "__main__":
    main()