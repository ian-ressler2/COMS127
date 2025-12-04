# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a base and a height of a rectangle and provides them the perimeter

# CITATION - URL: https://www.tutorialspoint.com/python-program-to-find-perimeter-of-rectangle
# CITATION - Author: Ayush Mishra
# CITATION - Date Written: 1-15-25
# CITATION - Date Accessed: 9-10-25

# base = int(input("Enter a base length: "))
# height = int(input("Enter a height: "))
# perimeter = 2 * (base + height)
# print(f"The perimeter of the rectangle is {perimeter}")

def rectanglePerimeter(base, height):
# CITATION - Calculates the rectangle perimeter
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    perimeter = (2*base)+(2*height)
    return perimeter

def main():
    base = int(input("Please Enter a Base: "))
    height = int(input("Please Enter a Height"))
    answer = rectanglePerimeter(base, height)
    print("Your Perimeter is: ", answer)

if __name__ == "__main__":
    main()