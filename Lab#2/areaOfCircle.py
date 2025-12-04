# Ian Ressler                   9-10-25
# Lab Week 3 - This code prompts the user to input a radius of a circle and provides them the area

# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-for-program-to-find-area-of-a-circle/
# CITATION - Author: None Listed
# CITATION - Date Written: 7-23-25
# CITATION - Date Accessed: 9-10-25

import math
radius = int(input("Enter a radius length: "))
area = math.pi * (radius ** 2)
print(f"The area of the circle is {area}")