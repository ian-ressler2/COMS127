# Ian Ressler                 9/22/25
# This code estimates the square root of a number as input by the user

# CITATION URL: https://www.cuemath.com/algebra/square-root-of-2/
# CITATION Date Accessed : 9/22/25

def sqrtIter(x, iterations):
    # Ian Ressler
    # 9/22/25
    # Performs the square root estimation from x and y
    y = (x + 1) / 2
    for i in range(iterations):
        y = ((x / y) + y ) / 2
    return y


def main():
    x = int(input("Please Enter an integer: "))
    iterations = int(input("Please Enter a Number of Iterations: "))
    answer = sqrtIter(x, iterations)
    print("The answer is: ", answer)

if __name__ == "__main__":
    main()