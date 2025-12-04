# Ian Ressler 10/28/25
# This takes a list and sees if the list is palindromic

def getInputList():
    x = []
    while True:
        y = input("Enter a string for the list: ")
        if y == "*":
            break
        else:
            x.append(y)
    return x

def palindromeList(y):
    for i in range(len(y) // 2):
        if y[i] != y[len(y) -1 - i]:
            return False
    return True

def main():
    palList = getInputList()
    result = palindromeList(palList)
    print("Palindrome List: ", result)

if __name__ == "__main__":
    main()