# Ian Ressler 10/28/25
# This will find the min or max in a list


def findMinMax():
    x = []
    z = True
    while z == True:
        y = (input("Please Enter an Integer for the List: "))
        if y == "*":
            break
        else:
            x.append(int(y))

    a = findMin(x)
    b = findMax(x)

    return a, b


def findMin(w):
    v = w[0]
    for ch in w:
        if ch < v:
            v = ch
    return v

def findMax(w):
    u = w[0]
    for ch in w:
        if ch > u:
            u = ch
    return u

def main():
    a, b = findMinMax()
    print("Minimum Value: ", a)
    print("Maximum Value: ", b)



if __name__ == "__main__":
    main()