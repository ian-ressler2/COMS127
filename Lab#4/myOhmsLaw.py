# Ian Ressler 9/24/25
# This is a collection of all of my Ohms Law Functions

def calculateVoltage(current, resistance):
# CITATION - Calculates the voltage
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-22-2025
    voltage = current * resistance
    return voltage

def calculateResistance(voltage, current):
# CITATION - Calculates the resistance
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-22-2025
    resistance = voltage / current
    return resistance

def calculateCurrent(voltage, resistance):
# CITATION - Calculates the current
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-2025
    current = voltage / resistance
    return current