# Ian Ressler 10/8/2025
# This takes a user input from the user and makes a right triangle from * according to the integer the user provides


def starRightTriangle(num):
    for x in range(1, num+1):
        print("*" * x)



def main():
    num = int(input("Please Enter an Integer: "))
    starRightTriangle(num)




if __name__ == "__main__":
    main()





    # x = 1
    # while x <= num:
    #     print("*" * x)
    #     x = x + 1