# Ian Ressler 8/10/25
# This code makes a tridecagon system in turtle

import turtle
from tridecagonTurtle import tridecagonTurtle
import random

def createLSystem(numIters,axiom):
    startString = axiom
    endString = ""
    for i in range(numIters):
        endString = processString(startString)
        startString = endString

    return endString

def processString(oldStr):
    newstr = ""
    for ch in oldStr:
        newstr = newstr + applyRules(ch)

    return newstr

def applyRules(ch):
    newstr = ""
    if ch == 'F':
        newstr = 'F-t+FpF-t'   # Rule 1
    else:
        newstr = ch    # no rules apply so keep the character

    return newstr

def drawLsystem(aTurtle, instructions, angle, distance):
    for cmd in instructions:
        if cmd == 'F':
            aTurtle.forward(distance)
        elif cmd == 'B':
            aTurtle.backward(distance)
        elif cmd == '+':
            aTurtle.right(angle)
        elif cmd == '-':
            aTurtle.left(angle)
        elif cmd == 't':
            s = random.randint(-10, 10)
            x = random.randint(-10, 10)
            y = random.randint(-10, 10)
            tridecagonTurtle(s, x, y, aTurtle)
        elif cmd == 'p':
            aTurtle.penup()
            randomx = random.randint(-100, 100)
            randomy = random.randint(-100, 100)
            aTurtle.goto(randomx, randomy)
            aTurtle.pendown()


def main():
    inst = createLSystem(2, "F")   # create the string
    print(inst)
    t = turtle.Turtle()            # create the turtle
    wn = turtle.Screen()

    t.up()
    t.back(200)
    t.down()
    t.speed(9)
    drawLsystem(t, inst, 60, 5)   # draw the picture
                                  # angle 60, segment length 5
    wn.exitonclick()

main()
