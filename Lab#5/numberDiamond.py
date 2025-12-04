# Ian Ressler 10/8/2025
# This code does what the other one did but also makes it go back down turning a pyramid into a diamond


def numberDiamond(num):
    for i in range(1, num+1):
        for j in range((num - i)):
            print(" ", end = "")
        for k in range(1, i+1):
                print(str(k), end = " ")
        print()
    for l in range(num-1, -1, -1):
        for m in range((num - l)):
              print(" ", end = "")
        for n in range(1, l+1, 1):
            print(str(n), end = " ")
        print()
    


def main():
    num = int(input("Please Enter an Integer: "))
    numberDiamond(num)





if __name__=="__main__":
    main()






# def numberDiamond(num):
#     for i in range(1, num+1):
#         for j in range((num - i)):
#             print(" ", end = "")
#         for k in range(1, i+1):
#                 print(str(k), end = " ")
#         print()
#     for l in range(num-2, -1, -1):
#         for m in range(((num - l)-1)):
#               print(" ", end = "")
#         for n in range(l+1, 0, -1):
#             print(str(n), end = " ")
#         print()
    
