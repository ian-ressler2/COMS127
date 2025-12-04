# Ian Ressler 10/1/2025
# This is a choose your own adventure story

def main():
    print("Welcome to the Ultimate Football Adventure")
    print("By Ian Ressler")
    print()
    print("You are an NFL prospect and are preparing to show your skill at the NFL Combine. You wake up 1 day before the event.")

    choice1 = input("Do you want to [workout], [snack], [sleep in]: ")

    if choice1 == "workout":
        print("You decide to workout")
        choice2 = input("Do you workout [legs], [arms], or [chest]: ")

        if choice2 == "legs":
            print("You choose to do Leg Day. You get halfway through a squat and feel a pain in your leg.")
            choice3 = input("Do you [finish] the set, or [bail] on the rep?: ")

            if choice3 == "finish":
                print("You decide to finish the set. Your ACL tears on the final rep and your potential NFL career is over")
            
            elif choice3 == "bail":
                print("You bail on the rep and save your legs.  You are healthy for the Combine and get drafted in the 3rd Round")
        
        elif choice2 == "arms":
            print("You decide to workout your arms. You contemplate if you need a spotter or not.")
            choice3 = input("Do you [get] spotter or go [solo]: ?")

            if choice3 == "get":
                print("You get a spotter and he saves you from dropping the bar on your head. You survive and get drafted in the 2nd Round")

            elif choice3 == "solo":
                print("You go solo and drop a bar on your head. You get knocked out and die. No NFL career for you...")

        elif choice2 == "chest":
            print("You decide to hit chest day hard. Midway through, a coach from the NFL Combine spots you.")
            choice3 = input("Do you [impress] him with your strength or [ignore] him and keep training?: ").lower()

            if choice3 == "impress":
                print("You show off with some big reps. The coach is impressed, and you rise up to a 1st Round Draft Pick!")

            elif choice3 == "ignore":
                print("You ignore the coach and focus on your training. You're in great shape but miss out on making a big impression. You get drafted in the 4th Round.")

    elif choice1 == "snack":
        print("You head to the kitchen for a quick snack.")
        choice2 = input("Do you eat [pizza], [protein bar], or [candy]?: ").lower()

        if choice2 == "pizza":
            print("The pizza tastes great but makes you sluggish. You underperform at the Combine and go undrafted.")

        elif choice2 == "protein bar":
            print("Smart choice! You fuel up and feel strong. At the Combine you post elite numbers and become a 1st Round Pick!")

        elif choice2 == "candy":
            print("The sugar rush hits hard, but you crash during drills. You slip to the 6th Round of the Draft.")

    elif choice1 == "sleep in":
        print("You decide to sleep in to be well-rested.")
        choice2 = input("Do you sleep until [noon] or wake up [early] anyway?: ").lower()

        if choice2 == "noon":
            print("You oversleep and miss your flight to the Combine. NFL teams cross you off their boards.")
            
        elif choice2 == "early":
            print("You wake up refreshed and focused. You crush the Combine and are drafted in the 1st Round!")

    else:
        print("You hesitated too long. Your dream slips away and you never make it to the NFL.")

if __name__ == "__main__":
    main()