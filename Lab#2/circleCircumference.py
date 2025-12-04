# Ian Ressler                   9-10-25
# Lab Week 3 - This code prompts the user to input a radius of a circle and provides them the circumference

# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-to-find-area-and-circumference-of-circle/
# CITATION - Author: None Listed
# CITATION - Date Written: 7-23-25
# CITATION - Date Accessed: 9-10-25

import math
radius = int(input("Enter a radius length: "))
circumference = 2 * math.pi * radius
print(f"The circumference of the circle is {circumference}")