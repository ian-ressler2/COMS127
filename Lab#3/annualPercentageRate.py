# Ian Ressler                   9-10-25
# Lab Week 3 - This code prompts the user to input an interest charge, fee, loan amount, and day in term and provides an APR
# CITATION - URL: https://stackoverflow.com/questions/7585163/calculate-apr-annual-percentage-rate-programmatically
# CITATION - Author: None Listed
# CITATION - Date Written: February 2019
# CITATION - Date Accessed: 9-10-25

# interest_charges = int(input("Enter the interest charges: "))
# fees = int(input("Enter fees: "))
# loan_amount = int(input("Enter loan amount: "))
# days_in_term = int(input("Enter the days in term: "))
# APR = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
# print(f"The the APR is {APR}")

def annualPercentageRate(interest_charges, fees, loan_amount, days_in_term):
    APR = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
    return APR

def main():
    interest_charges = int(input("Enter the interest charges: "))
    fees = int(input("Enter fees: "))
    loan_amount = int(input("Enter loan amount: "))
    days_in_term = int(input("Enter the days in term: "))
    answer = annualPercentageRate(interest_charges, fees, loan_amount, days_in_term)
    print("Your Answer Is: ", answer)

if __name__ == "__main__":
    main()
