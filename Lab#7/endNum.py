# Ian Ressler 10/28/25
# This takes a list and moves the order around so num is at the end

def getInputList():
    intList = []
    while True:
        value = input("Enter an Integer: ")
        if value == "*":
            break
        else:
            intList.append(int(value))
    return intList


def endNum(intList, num):
    newList = []
    numList = []
    for x in intList:
        if x == num:
            numList.append(x)
        else:
            newList.append(x)
    return newList + numList


def main():
    intList = getInputList()
    num = int(input("Enter a number to move to end: "))
    result = endNum(intList, num)
    print("Original List: ", intList)
    print("Modified List: ", result)


if __name__ == "__main__":
    main()