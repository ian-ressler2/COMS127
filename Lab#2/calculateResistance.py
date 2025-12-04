# Ian Ressler                   9-10-25
# Lab Week 3 - This code prompts the user to input a current and a voltage and provides them the resistance
# CITATION - URL: https://jonlabelle.com/snippets/view/python/calculate-ohms-law-in-python
# CITATION - Author: Jon LaBelle
# CITATION - Date Written: 2025
# CITATION - Date Accessed: 9-10-25

voltage = int(input("Enter a voltage: "))
current = int(input("Enter a current: "))
resistance = voltage / current
print(f"The the resistance is {resistance}")