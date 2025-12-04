# Ian Ressler                   9-10-25
# Lab Week 3 - This code prompts the user to input a principal amount, interest rate, coumpounds per year, and time in years and provides an APR
# CITATION - URL: https://www.geeksforgeeks.org/python/python-program-for-compound-interest/
# CITATION - Author: None Listed
# CITATION - Date Written: 7-23-25
# CITATION - Date Accessed: 9-10-25

principal = int(input("Enter the principal: "))
interest_rate = int(input("Enter interest_rate: "))
compounds = int(input("Enter compounds per year: "))
years = int(input("Enter the time in years: "))
accrued_amount = principal * (1+(interest_rate/100) / compounds)**(compounds * years)
print(f"The the accrued amount is {accrued_amount}")