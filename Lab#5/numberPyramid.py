# Ian Ressler 10/8/2025
# This code takes an integer input from the user and outputs a number pyramid


def numberPyramid(num):
    for i in range(1, num+1):
        for j in range((num - i)):
            print(" ", end = "")
        for k in range(1, i+1):
                print(str(k), end = " ")
        print()



def main():
    num = int(input("Please Enter an Integer: "))
    numberPyramid(num)





if __name__=="__main__":
    main()