# Ian Ressler 8/10/25
# This code finds a substring from a string



def findSubStringV1(string, substring):
    index = string.find(substring)
    return index

def findSubStringV2(string, substring):
    if substring in string:
        return string.index(substring)
    else:
        return -1
    
def findSubStringV3(string, substring):
    for i in range(len(string) - len(substring) + 1):
        x = True
        for j in range(len(substring)):
            if string[i+j] != substring[j]:
                x = False
                break
        if x:
            return i
    return -1

def main():
    string = input("Please Input a String: ")
    substring = input("What do you want to find?: ")
    answer = findSubStringV1(string, substring)
    print(answer)
    answer = findSubStringV2(string, substring)
    print(answer)
    answer = findSubStringV3(string, substring)
    print(answer)




if __name__ == "__main__":
    main()