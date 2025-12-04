# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a radius of a circle and provides them the area

# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-for-program-to-find-area-of-a-circle/
# CITATION - Author: None Listed
# CITATION - Date Written: 7-23-25
# CITATION - Date Accessed: 9-10-25

# import math
# radius = int(input("Enter a radius length: "))
# area = math.pi * (radius ** 2)
# print(f"The area of the circle is {area}")

import math

def areaOfCircle(radius):
# CITATION - Performs the Area of a Circle Equation
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    area = math.pi * (radius**2)
    return area

def main():
    radius = int(input("Please Enter a Radius: "))
    answer = areaOfCircle(radius)
    print("Your Area is: ", answer)

if __name__ == "__main__":
    main()