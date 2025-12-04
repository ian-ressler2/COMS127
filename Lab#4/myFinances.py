# Ian Ressler 9/24/25
# This is a collection of functions that deal with financial calculations

def annualPercentageRate(interest_charges, fees, loan_amount, days_in_term):
    APR = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
    return APR

def compoundAmount(principal, interest_rate, compounds, years):
# CITATION - Calculates the compound interest amount
# CITATION - Author: Ian Ressler
# CITATION - Date Written: 9-18-25
    accrued_amount = principal * (1+(interest_rate/100) / compounds)**(compounds * years)
    return accrued_amount