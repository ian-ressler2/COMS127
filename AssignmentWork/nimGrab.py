# Ian Ressler     10/08/2025
# Assignment #3
# This is the game of NIM. You can play another player or Computer

import random

print()
print("NIMGRAB!")
print()
print("By: Ian Ressler")
print("[COM S 1270 4]")
print()


def nimGrab():
    b = input("Do you Want to Play against [c]omputer or [p]layer?: ")
    if b == "c":
        print()
        print("So you Think you can Challenge the ULTIMATE NIMGRAB BOT? Let's See how you do...")
        print()
        bars = random.randint(20, 25)
        while bars > 0:
            print("Items Left: ", bars)
            print(bars * "|")
            print()
            p1 = int(input("How Many Will You Take (1-3)?: "))
            if p1 == 1 or p1 == 2 or p1 == 3:
                if p1 > bars:
                    print()
                    print("You cant take that Many!!!")
                    print()
                    continue
                print()
                print("You Took", p1)
                bars = bars - p1
                if bars == 0:
                    print()
                    print("You Took the Last Bar! YOU LOSE!!!!!!")
                    print()
                    break
                else:
                    pass
                print("Items Left: ", bars)
                print(bars * "|")

                if bars > 3:
                    pc = random.randint(1, 3)
                elif bars == 3:
                    pc = 2
                elif bars == 2:
                    pc = 1
                else: 
                    pc = 1

                print()
                print("I Take", pc)
                print()
                bars = bars - pc
                if bars == 0:
                    print()
                    print("I Took The Last Bar, You Actually Beat Me!!! It must be a Fluke, You Must Have Cheated!!!")
                    print()
                    break
                else:
                    pass 
            else:
                print()
                print("CANT YOU READ!!! PICK ONE TO THREE BARS!!!")
                print()
                continue
        main()
        
    elif b == "p":
        print()
        print("Player vs Player")
        print()
        bars = random.randint(20, 25)
        turn =  1

        while bars > 0:
            print("Items Left: ", bars)
            print(bars * "|")
            print()
            print("Player", turn, "'s Turn")
            p = int(input("How Many Will You Take (1-3)?: "))
            if p == 1 or p == 2 or p == 3:
                if p > bars:
                    print()
                    print("You cant take that Many!!!")
                    print()
                    continue
                print()
                print("Player", turn, "Took", p)
                print()
                bars = bars - p
                if bars == 0:
                    print()
                    print("Player", turn, "took the LAST BAR!!! THEY LOSE!!!")
                    print()
                    break
                else: 
                    pass

                if turn == 1:
                    turn = 2
                else:
                    turn = 1

            else:
                print()
                print("CANT YOU READ!!! PICK ONE TO THREE BARS!!!")
                print()
                continue
        main()

    else:
        print()
        print("Please Enter [c] or [p]")
        print()
        nimGrab()


def main():
    a = input("Would you like to [p]lay, look at the [r]ules, or [q]uit?: ")
    if a == "q":
        print()
        print("Ok, See you Next Time!")
        print()
    elif a == "r":
        print("Ok, Here are the Rules: ")
        print()
        print("There Will be a row of Sticks Placed in front of the Players")
        print()
        print("The Players will Take Turns Taking sticks until there are none left")
        print()
        print("The Player who Takes the Last Stick Loses")
        print()
        print("You can Choose to take Either 1, 2, or 3 Sticks")
        print()
        main()
    elif a == "p":
        print()
        nimGrab()
    else:
        print()
        print("Please Enter p, r, or q...")
        print()
        main()






if __name__ == "__main__":
    main()