# Ian Ressler 9/24/25
# This is a collection of my functions that deal with physics

def distanceSpeedTime(speed, time):
# CITATION - Calculates the distance using speed and time
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    distance = speed * time
    return distance

def velocityAccelerationTime(initial_velocity, time, acceleration):
# CITATION - Calculates the final velocity
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    final_velocity = initial_velocity + (acceleration * time)
    return final_velocity