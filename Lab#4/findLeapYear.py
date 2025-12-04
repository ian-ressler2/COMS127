# Ian Ressler 10/1/2025
# This will calculate whether it is a leap year or not



def findLeapYear(year):
    if (year%4) == 0:
        if (year%100) == 0:
            if (year%400) == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False
    




def main():
    year = int(input("Please Enter the Year to Test: "))
    answer = findLeapYear(year)
    if answer:
        print("Yes, it is a leap year")
    else:
        print("No, its not a leap year")


if __name__ == "__main__":
    main()