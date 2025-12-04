# Ian Ressler 9/24/25
# This code imports all of the functions from the other modules to use

import myFinances
import myOhmsLaw
import myPhysics
import myShapes


def main():
    going = True
    while going:
        choice = input("What would you like to do? ([s]hapes, [p]hysics, [o]hmslaw, [f]inances, [q]uit): ")
        if choice == "s":
            operation = input("Which Operation? ([ar]area of rectangle, [ac]area of circle, [pr]perimeter of rectangle, [cc]circumference of circle): ")
            if operation == "ar":
                base = int(input("Please Enter the Base: "))
                height = int(input("Please Enter the Height: "))
                answer = myShapes.areaOfRectangle(base, height)
                print(f"The Answer is: {answer}")
            elif operation == "ac":
                radius = int(input("Please Enter a Radius: "))
                answer = myShapes.areaOfCircle(radius)
                print(f"The Answer is: {answer}")
            elif operation == "pr":
                base = int(input("Please Enter the Base: "))
                height = int(input("Please Enter the Height: "))
                answer = myShapes.rectanglePerimeter(base, height)
                print(f"The Answer is: {answer}")
            elif operation == "cc":
                radius = int(input("Please Enter a Radius: "))
                answer = myShapes.circleCircumference(radius)
                print(f"The Answer is: {answer}")
            else:
                print("Try Again")
        elif choice == "p":
            operation = input("Which Operation? ([d]istanceSpeedTime, [v]elocityAccelerationTime): ")
            if operation == "d":
                speed = int(input("Please Enter a Speed: "))
                time = int(input("Please Enter a Time (seconds): "))
                answer = myPhysics.distanceSpeedTime(speed, time)
                print(f"The Answer is: {answer}")
            elif operation == "v":
                initial_velocity = int(input("Please Enter an Initial Velocity: "))
                time = int(input("Please Enter a Time: "))
                acceleration = int(input("Please Enter an Acceleration: "))
                answer = myPhysics.velocityAccelerationTime(initial_velocity, time, acceleration)
                print(f"Your Answer is: {answer}")
            else:
                print("Try Again")
        elif choice == "o":
            operation = input("Which Operation? ([cv]Calculate Voltage, [cr]Calculate Resistance, [cc]Calculate Current)): ")
            if operation == "cv":
                current = int(input("Please Enter a Current: "))
                resistance = int(input("Please Enter a Resistance: "))
                answer = myOhmsLaw.calculateVoltage(current, resistance)
                print(f"The Answer is {answer}")
            elif operation == "cr":
                voltage = int(input("Please Enter a Voltage: "))
                current = int(input("Please Enter a Current: "))
                answer = myOhmsLaw.calculateResistance(voltage, current)
                print(f"The Answer is {answer}")
            elif operation == "cc":
                voltage = int(input("Please Enter a Voltage: " ))
                resistance = int(input("Please Enter a Resistance: "))
                answer = myOhmsLaw.calculateCurrent(voltage, resistance)
                print(f"The Answer is {answer}")
            else:
                print("Try Again")
        elif choice == "f":
            operation = input("Which Operation? ([apr]annualPercentageRate, [ca]compoundAmount): ")
            if operation == "apr":
                interest_charges = int(input("Please Enter the Interest Charges: "))
                fees = int(input("Please Enter the Fees: "))
                loan_amount = int(input("Please Enter the Loan Amount: "))
                days_in_term = int(input("Please Enter the Days in Term"))
                answer = myFinances.annualPercentageRate(interest_charges, fees, loan_amount, days_in_term)
                print(f"The Answer is {answer}")
            elif operation == "ca":
                principal = int(input("Please Enter a Principal: "))
                interest_rate = int(input("Please Enter the Interest Rate"))
                compounds = int(input("Please Enter the Compounds: "))
                years = int(input("Please Enter the Years: "))
                answer = myFinances.compoundAmount(principal, interest_rate, compounds, years)
                print(f"The Answer is: {answer}")
            else:
                print("Try Again")
        elif choice == "q":
            going = False
        else:
            print("Try Again")



if __name__ == "__main__":
    main()