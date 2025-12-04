# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a distance and time and gives them speed

# CITATION - URL: https://www.geeksforgeeks.org/dsa/calculate-speed-distance-time/
# CITATION - Author: None Listed
# CITATION - Date Written: 2-17-23
# CITATION - Date Accessed: 9-10-25

# speed = int(input("Enter a distance in meters: "))
# time = int(input("Enter a time in seconds: "))
# distance = speed * time
# print(f"The distance is {distance} meters")

def distanceSpeedTime(speed, time):
# CITATION - Calculates the distance using speed and time
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    distance = speed * time
    return distance

def main():
    speed = int(input("Enter a distance in meters: "))
    time = int(input("Enter a time in seconds: "))
    answer = distanceSpeedTime(speed, time)
    print("Your Distance Is: ", answer)

if __name__ == "__main__":
    main()