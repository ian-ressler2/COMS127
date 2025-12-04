# Ian Ressler              9/23/2025
# Assignment 2
#
# This assignment can be a basic 7 operation calculator
# It can also become a lucky number generator!

import random

print("Lucky Calculator")
print()
print("By: Ian Ressler")
print()
print("[COM S 1270 4]")
print()
print("What Would You Like to Do?")
print()

def calculator():
    # Ian Ressler 9/24/25
    # Takes the input and calculation for the Calculator portion
    print()
    x = int(input("Please input your first integer: "))
    f = input("Please Enter a Function (+, -, /, *, **, //, %): ")
    y = int(input("Please input your second integer: "))
    
    if (f == "/" or f =="//" or f =="%") and y == 0:
        print("Error: Divide by 0, Try Again")
        calculator()
        return

    if f == "+":
        print("The Answer is: ", x + y)
    elif f == "-":
        print("The Answer is: ", x - y)
    elif f == "/":
        print("The Answer is: ", x / y)
    elif f == "*":
        print("The Answer is: ", x * y)
    elif f == "**":
        print("The Answer is: ", x ** y)
    elif f == "//":
        print("The Answer is: ", x // y)
    elif f == "%":
        print("The Answer is: ", x % y)
    else:
        print("Invalid Operator, Please Try Again: ")
        calculator()


def luckynumber():
    # Ian Ressler 9/24/2025
    # This will take 2 inputs from the user and generate a lucky number
    print()

    a = int(input("Please Enter an Integer: "))
    b = int(input("Please Enter Another Integer (Greater than Previous): "))

    number = random.randint(a, b)
    print("Your Lucky Number is: ", number)





def main():
    i = input("[c]alculator, [l]ucky number, [q]uit: ")
    if i == "c":
        calculator()
    elif i == "l":
        luckynumber()
    elif i == "q":
        print("See Ya Later!")
    else:
        print("Error: That was not a Choice, Try Again.")
        main()





if __name__ == "__main__":
    main()