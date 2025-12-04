# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a radius of a circle and provides them the circumference

# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-to-find-area-and-circumference-of-circle/
# CITATION - Author: None Listed
# CITATION - Date Written: 7-23-25
# CITATION - Date Accessed: 9-10-25

# import math
# radius = int(input("Enter a radius length: "))
# circumference = 2 * math.pi * radius
# print(f"The circumference of the circle is {circumference}")

import math

def circleCircumference(radius):
# CITATION - Calculates the Circle Circumference
# CITATION - Author: Ian Ressler
# CITATION - Date Accessed: 9-18-25
    circumference = (2)*(math.pi)*(radius)
    return circumference

def main():
    radius = int(input("Please Enter a Radius: "))
    answer = circleCircumference(radius)
    print("Your Answer is:", answer)

if __name__ == "__main__":
    main()
