# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a base and a height of a rectangle and provides them the area

# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-to-find-area-of-rectangle/
# CITATION - Author: None Listed
# CITATION - Date Written: 7-23-25
# CITATION - Date Accessed: 9-10-25

# base = int(input("Enter a base length: "))
# height = int(input("Enter a height: "))
# area = base * height
# print(f"The area of the rectangle is {area}")


def areaOfRectangle(base, height):
# CITATION - Performs the Area of a Rectangle FUnction
# CITATION - Author: Ian Ressler
# CITATION - Date Accessed: 9-18-25
    area = (base * height)                 
    return area

def main():
    base = int(input("Please Enter a Base: "))
    height = int(input("Please Enter a Height: "))
    answer = areaOfRectangle(base, height)
    print("Your area is:", answer)


if __name__=="__main__":
    main()



