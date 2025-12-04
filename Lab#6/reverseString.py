# Ian Ressler 8/8/25
# This program reverses a string


def reverseStringV1(string):
    reversed_string = string[::-1]
    return reversed_string

def reverseStringV2(string):
    reversed_string = "".join(reversed(string))
    return reversed_string

def reverseStringV3(string):
    reversed_string = ""
    for i in range(len(string)-1,-1, -1):
        reversed_string = reversed_string + string[i]
    return reversed_string

def reverseStringV4(string):
    x = 1
    reversed_string = ""
    for i in string:
        reversed_string = reversed_string + string[-x]
        x= x+1
    return reversed_string

def reverseStringV5(string):
    x = 1
    reversed_string = ""
    while x <= len(string):
        reversed_string = reversed_string + string[-x]
        x = x+1
    return reversed_string

            

def main():
    string = input("Please Enter what you want Reversed: ")
    answer = reverseStringV1(string)
    print(answer)
    answer = reverseStringV2(string)
    print(answer)
    answer = reverseStringV3(string)
    print(answer)
    answer = reverseStringV4(string)
    print(answer)
    answer = reverseStringV5(string)
    print(answer)



if __name__ == "__main__":
    main()