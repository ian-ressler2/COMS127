# Ian Ressler 10/28/25
# This rotates a list depending on a given amount

def getInputList():
    intList = []
    while True:
        value = input("Enter an Integer: ")
        if value == "*":
            break
        else:
            intList.append(int(value))

    return intList

def rotateList(intList, r):
    x = len(intList)
    if x == 0:
        return intList
    r = r % x
    if r == 0:
        return intList
    elif r > 0:
        return intList[-r:] + intList[:-r]
    else:
        r = abs(r)
        return intList[r:] + intList[:r]

def main():
    intList = getInputList()
    r = int(input("Enter a rotation amount: "))
    rotated = rotateList(intList, r)
    print("Original List: ", intList)
    print("RotatedList: ", rotated)

if __name__ == "__main__":
    main()