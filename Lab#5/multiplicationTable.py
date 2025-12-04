# Ian Ressler 10/7/25
# This code prints a multiplication table to assist in multipolication


def multiplicationTable(lowNum, highNum):
    for i in range(lowNum, highNum + 1):
        for j in range(lowNum, highNum + 1):
            print(str(i * j).rjust(4), end = " ")
        print()


def main():
    lowNum = int(input("Please Enter the Lower Number: "))
    highNum = int(input("Please Enter a High Number: "))
    multiplicationTable(lowNum, highNum)





if __name__ == "__main__":
    main() 