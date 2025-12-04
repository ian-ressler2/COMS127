# Ian Ressler 11/19/25
# This is Rock Paper Scissors

import random

def doComputerMove():
    return random.choice(["rock", "paper", "scissors"])

def findWinner(playerMove, computerMove):
    if playerMove == computerMove:
        return "tie"
    elif playerMove == "rock" and computerMove == "scissors":
        return playerMove
    elif playerMove == "paper" and computerMove == "rock":
        return playerMove
    elif playerMove == "scissors" and computerMove == "paper":
        return playerMove
    else:
        return computerMove
    
def play(playerMove):
    computerMove = doComputerMove()
    winner = findWinner(playerMove, computerMove)
    if winner == "tie":
        return "tie"
    elif winner == playerMove:
        return "You Win!"
    else:
        return "You Lost! The Computer Beat You"
    
def main():
    print("This is Rock Paper Scissors")
    rounds = int(input("How many rounds?: "))
    while rounds % 2 == 0 or rounds < 1:
        print("enter a positive odd number")
        rounds = int(input("enter positive odd number of rounds: "))
    
    humanScore = 0
    computerScore = 0
    maxWins = (rounds // 2) + 1

    for i in range(rounds):
        humanMove = input("pick your move: ")
        while humanMove not in ["rock", "paper", "scissors"]:
            print("pick one of the three moves possible")
            humanMove = input("pick rock paper or scissors: ")

        result = play(humanMove)
        print(result)

        if result == "You Win!":
            humanScore += 1
        elif result == "You Lost! The Computer Beat You":
            computerScore += 1

        print(f"score: You ({humanScore}), Computer ({computerScore})")
    
        if humanScore == maxWins or computerScore == maxWins:
            break

    if humanScore > computerScore:
            print("You won the most rounds!")
    elif computerScore > humanScore:
            print("computer won the most rounds!")
    else:
            print("draw")

if __name__ == "__main__":
    main()