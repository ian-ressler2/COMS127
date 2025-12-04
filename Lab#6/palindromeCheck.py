# Ian Ressler 8/8/25
# This program looks for palindromes from a string

import reverseString


def palindromeCheckV1(string):
    reversed_string = reverseString.reverseStringV1(string)
    if reversed_string == string:
        print("It is a Palindrome!")
    else:
        print("Sorry it is not a palindrome")

def palindromeCheckV2(string):
    x = len(string)
    for i in range(x//2):
        if string[i] != string[x-1-i]:
            return False
    return True


    


def main():
    string = input("Enter a String to Check: ")
    palindromeCheckV1(string)
    answer = palindromeCheckV2(string)
    # print(answer)
    if answer:
        print("Yes it is a palindrome")
    else:
        print("nope, not a palindrome")



if __name__ == "__main__":
    main()