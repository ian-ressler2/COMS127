# Ian Ressler                   9-10-25
# Lab Week 3 - This code prompts the user to input an initial velocity and acceleration, as well as time and gives them final velocity

# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-to-calculate-acceleration-final-velocity-initial-velocity-and-time/
# CITATION - Author: None Listed
# CITATION - Date Written: 2-24-23
# CITATION - Date Accessed: 9-10-25

initial_velocity = int(input("Enter an initial velocity in meters per second: "))
time = int(input("Enter a time in seconds: "))
acceleration = int(input("Enter an acceleration in meters per second squared: "))
final_velocity = initial_velocity + (acceleration * time)
print(f"The final velocity is {final_velocity} meters per second")