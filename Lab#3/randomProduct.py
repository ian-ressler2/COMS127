# Ian Ressler                    9/22/2025
# This code takes 3 random integers and outputs a product conforming to an equation that we make them go through

import random

def randomProduct(a, b, c):
# Ian Ressler
# Created 9/22/2025
# takes the input of random numbers and makes a product
    product = random.randrange(b, c+1)
    for i in range(a-1):
        product = product * random.randrange(b, c+1)
    return product

def main():
    a = int(input("Please Enter an Integer: "))
    b = int(input("Please Enter another Integer: "))
    c = int(input("Please Enter a Third Integer thats greater than the previous: "))
    answer = randomProduct(a, b, c)
    print("Your Answer is: ", answer)



if __name__ == "__main__":
    main()