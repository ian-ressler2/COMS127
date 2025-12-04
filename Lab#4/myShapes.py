# Ian Ressler 9/24/25
# This is a collection of all of the shape related functions

import math

def areaOfRectangle(base, height):
# CITATION - Performs the Area of a Rectangle FUnction
# CITATION - Author: Ian Ressler
# CITATION - Date Accessed: 9-18-25
    area = (base * height)                 
    return area

def rectanglePerimeter(base, height):
# CITATION - Calculates the rectangle perimeter
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    perimeter = (2*base)+(2*height)
    return perimeter

def areaOfCircle(radius):
# CITATION - Performs the Area of a Circle Equation
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    area = math.pi * (radius**2)
    return area

def circleCircumference(radius):
# CITATION - Calculates the Circle Circumference
# CITATION - Author: Ian Ressler
# CITATION - Date Accessed: 9-18-25
    circumference = (2)*(math.pi)*(radius)
    return circumference