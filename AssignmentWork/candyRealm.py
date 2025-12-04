# Ian Ressler          December 3, 2025
# Assignment 6
# This is the game Candy Realm that is very similar to Candy Land

from colorama import init, Fore, Style
import random

print()
print("Candy Realm")
print()
print("By: Ian Ressler")
print()
print("[COM S 127 1]")
print()

init()

def tint(space):
    if space == "M":
        return Fore.MAGENTA + "M" + Style.RESET_ALL
    if space == "R":
        return Fore.RED + "R" + Style.RESET_ALL
    if space == "B":
        return Fore.BLUE + "B" + Style.RESET_ALL
    if space == "G":
        return Fore.GREEN + "G" + Style.RESET_ALL
    if space == "Y":
        return Fore.YELLOW + "Y" + Style.RESET_ALL
    if space == "C":
        return Fore.CYAN + "C" + Style.RESET_ALL
    return space

def build_board():
    board = ["START"]
    colors = ["M", "R", "B", "G", "Y", "C"]
    for i in range(40):
        board.append(colors[i % 6])
    board.append("GOAL")
    return board

def build_deck(copies):
    colors = ["M", "R", "B", "G", "Y", "C"]
    deck = []
    for i in range(copies):
        for c in colors:
            deck.append(c)
    random.shuffle(deck)
    return deck

def display_deck(deck):
    print("CARDS: ", end="")
    for card in deck:
        print(card, end=" ")
    print("")

def advance_player(board, position, card):
    last_space_before_goal = len(board) - 2
    new_position = position
    for i in range(position + 1, len(board) - 1):
        if board[i] == card:
            new_position = i
            break
    if position == last_space_before_goal:
        new_position = len(board) - 1
    return new_position

def display_board(board, players):
    output = ""
    for i in range(len(board)):
        colored = tint(board[i])
        markers = []
        for p in range(len(players)):
            if players[p] == i:
                markers.append("P" + str(p+1))
        if len(markers) > 0:
            output += "[" + colored
            for m in markers:
                output += " (" + m + ")"
            output += "]"
        else:
            output += "[" + colored + "]"
    print(output)

def human_action(player_num, deck):
    while True:
        print("player " + str(player_num + 1) + " - draw (d), shuffle (s), quit (q)")
        choice = input("> ").lower()
        if choice == "d":
            if len(deck) == 0:
                print("Reshuffling")
                return "reshuffle"
            card = deck[0]
            del deck[0]
            print("you picked " + card + "!")
            return card
        elif choice == "s":
            print("shuffling")
            random.shuffle(deck)
            return "shuffle"
        elif choice == "q":
            return "quit"
        else:
            print("choose a correct option")

def ai_action(player_num, deck):
    action = random.choice(["draw", "shuffle"])
    if action == "draw":
        if len(deck) == 0:
            print("AI player " + str(player_num + 1) + " reshuffled")
            return "reshuffle"
        card = deck[0]
        del deck[0]
        print("AI player " + str(player_num + 1) + " drew " + card)
        return card
    else:
        print("AI player " + str(player_num + 1) + " shuffled")
        random.shuffle(deck)
        return "shuffle"

def run_game():
    print("This is Candy Realm!!!")

    while True:
        try:
            humans = int(input("how many players? (1-4): "))
            if humans >= 1 and humans <= 4:
                break
            print("must be 1-4")
        except:
            print("pick a number")
    aiCount = 4 - humans

    while True:
        try:
            copies = int(input("how many decks?: "))
            if copies >= 1 and copies <= 5:
                break
            print("must be 1-5")
        except:
            print("enter a number")

    board = build_board()
    deck = build_deck(copies)
    players = [0, 0, 0, 0]
    total_players = humans + aiCount

    print("Game is starting")
    input("hit enter to continue the game")

    while True:
        for p in range(total_players):
            display_board(board, players)
            display_deck(deck)

            if p < humans:
                result = human_action(p, deck)
            else:
                result = ai_action(p, deck)

            if result == "quit":
                print("you have quit the game")
                return

            if result == "shuffle" or result == "reshuffle":
                if result == "reshuffle":
                    deck = build_deck(copies)
                continue

            players[p] = advance_player(board, players[p], result)
            print("Player " + str(p + 1) + " moved to space " + str(players[p]))

            if board[players[p]] == "GOAL":
                print("Player " + str(p + 1) + " is the winner")
                return

            input("click enter to continue the game")

def explain_rules():
    print("INSTRUCTIONS:")
    print("Draw a card that matches a color in front of you on the board")
    print("you move to the nearest space of that color")
    print("the first player to get to the end wins")
    print("The deck can be shuffled")
    print("AI players will do random things")

def start_menu():
    while True:
        print("Candy Realm")
        choice = input("[p]lay, [i]nstructions, [q]uit: ")
        if choice == "p":
            run_game()
        elif choice == "i":
            explain_rules()
        elif choice == "q":
            print("byeee")
            break
        else:
            print("Select a correct option")

start_menu()
