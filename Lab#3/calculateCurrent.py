# Ian Ressler                   9-17-25
# Lab Week 3 - This code prompts the user to input a voltage and a resistance and provides them the current
# CITATION - URL: https://jonlabelle.com/snippets/view/python/calculate-ohms-law-in-python
# CITATION - Author: Jon LaBelle
# CITATION - Date Written: 2025
# CITATION - Date Accessed: 9-10-25

# voltage = int(input("Enter a voltage: "))
# resistance = int(input("Enter a resistance: "))
# current = voltage / resistance
# print(f"The the current is {current}")

def calculateCurrent(voltage, resistance):
# CITATION - Calculates the current
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-2025
    current = voltage / resistance
    return current

def main():
    voltage = int(input("Please Enter a Voltage: "))
    resistance = int(input("Please Enter a Resistance: "))
    answer = calculateCurrent(voltage, resistance)
    print("Your Current Is: ", answer)

if __name__ == "__main__":
    main()