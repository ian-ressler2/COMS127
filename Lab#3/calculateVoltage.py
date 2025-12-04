# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a current and a resistance and provides them the voltage
# CITATION - URL: https://jonlabelle.com/snippets/view/python/calculate-ohms-law-in-python
# CITATION - Author: Jon LaBelle
# CITATION - Date Written: 2025
# CITATION - Date Accessed: 9-10-25

# current = int(input("Enter a current: "))
# resistance = int(input("Enter a resistance: "))
# voltage = current * resistance
# print(f"The the voltage is {voltage}")

def calculateVoltage(current, resistance):
# CITATION - Calculates the voltage
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-22-2025
    voltage = current * resistance
    return voltage

def main():
    current = int(input("Please Enter a Current: "))
    resistance = int(input("Please Enter a Resistance: "))
    answer = calculateVoltage(current, resistance)
    print("Your Voltage is: ", answer)

if __name__ == "__main__":
    main()