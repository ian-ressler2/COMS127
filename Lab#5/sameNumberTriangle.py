# Ian Ressle 10/8/2025
# This code is like a combination of 2 other projects. it takes a number and makes a triangle where each row is a new number


def sameNumberTriangle(num):
    for i in range(1, num+1):
        for j in range(1, i+1):
                print(str(i), end = " ")
        print()

def main():
    num = int(input("Please Enter an Integer: "))
    sameNumberTriangle(num)





if __name__ == "__main__":
    main()