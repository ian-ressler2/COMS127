# Ian Ressler 10/1/2025
# This Code calulates the amortization of a student loan


def studentLoanAmortization(principal, yearlyInterestRate, numberOfYears):
    monthlyInterestRate = yearlyInterestRate/12
    numberOfPayments = numberOfYears * 12
    monthlyPayment = principal * (monthlyInterestRate*(1+monthlyInterestRate)**numberOfPayments)/(((1+monthlyInterestRate)**numberOfPayments)-1)
    balance = principal
    print(f"{'Period':<8}{'Total Payment Due':<20}{'Computed Interest':<20}{'Principal Due':<15}{'Principal Balance':<20}")
    for period in range(1, numberOfPayments + 1):    
        interest = balance * monthlyInterestRate
        principalDue = monthlyPayment - interest
        balance = balance - principalDue
        print(f"{round(period, 2): <8} {round(monthlyPayment, 2): <20} {round(interest, 2):<20} {round(principalDue, 2): <15} {round(balance, 2): <20}")


def main():
    principal = float(input("Please Enter the Principal Amount: "))
    yearlyInterestRate = float(input("Please Enter a Yearly Interest Rate as a Decimal: "))
    numberOfYears = int(input("Enter the Number of Years: "))
    studentLoanAmortization(principal, yearlyInterestRate, numberOfYears)
    

if __name__ == "__main__":
    main()