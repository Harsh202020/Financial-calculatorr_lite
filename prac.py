from tabulate import tabulate

def format_amount(amount):
    return '{:,.2f}'.format(amount)

def format_amount_no_exp(amount):
    return '{:,.0f}'.format(amount)

def simple_interest():
    p = int(input("Enter Principle amount:"))
    r = float(input("Enter annual rate of return:"))
    t = int(input("Enter time in years: "))
    interest = p * r * t / 100
    print("The total interest on amount is:", format_amount(interest))
    total_amount = p + interest
    table = []
    for year in range(1, t + 1):
        table.append([year, format_amount_no_exp(p), format_amount_no_exp(interest), format_amount_no_exp(total_amount)])
        p += interest
    print(tabulate(table, headers=["Year", "Principal Amount", "Interest", "Total Amount"], tablefmt="grid"))

def simple_interest_with_maturity():
    p = int(input("Enter Principle amount:"))
    r = float(input("Enter annual rate of return:"))
    t = int(input("Enter time in years: "))
    interest = p * r * t / 100
    print("The total interest on amount is:", format_amount(interest))
    total_amount = p + interest
    table = []
    for year in range(1, t + 1):
        table.append([year, format_amount_no_exp(p), format_amount_no_exp(interest), format_amount_no_exp(total_amount)])
        p += interest
    print(tabulate(table, headers=["Year", "Principal Amount", "Interest", "Total Amount"], tablefmt="grid"))
    print("The total maturity amount is:", format_amount(total_amount))

def compound_interest():
    p = int(input("Principle amount:"))
    r = float(input("Rate of return:"))
    t = int(input("Tenure in Years:"))
    total_amount = p
    table = []
    for year in range(1, t + 1):
        interest = total_amount * r / 100
        total_amount += interest
        table.append([year, format_amount_no_exp(p), format_amount_no_exp(interest), format_amount_no_exp(total_amount)])
    print(tabulate(table, headers=["Year", "Principal Amount", "Interest", "Total Amount"], tablefmt="grid"))
    print("The total maturity amount is:", format_amount(total_amount))

def compound_interest_with_maturity():
    p = int(input("Principle amount:"))
    r = float(input("Rate of return:"))
    t = int(input("Tenure in Years:"))
    total_amount = p
    table = []
    for year in range(1, t + 1):
        interest = total_amount * r / 100
        total_amount += interest
        table.append([year, format_amount_no_exp(p), format_amount_no_exp(interest), format_amount_no_exp(total_amount)])
    print(tabulate(table, headers=["Year", "Principal Amount", "Interest", "Total Amount"], tablefmt="grid"))
    print("The total maturity amount is:", format_amount(total_amount))

def income_tax_calculator():
    income = float(input("Yearly income:"))
    if income <= 500000:
        tax = 0
    elif 500000 < income <= 750000:
        tax = (income - 500000) * 0.10
    elif 750000 < income <= 1000000:
        tax = 25000 + (income - 750000) * 0.15
    elif 1000000 < income <= 1250000:
        tax = 50000 + (income - 1000000) * 0.20
    elif 1250000 < income <= 1500000:
        tax = 100000 + (income - 1250000) * 0.25
    elif income > 1500000:
        tax = 125000 + (income - 1500000) * 0.30
    print("Income:", format_amount(income))
    print("Tax:", format_amount(tax))

while True:
    print("\nSelect an option:")
    print("1. Simple Interest Calculator")
    print("2. Simple Interest Calculator with Maturity Value")
    print("3. Compound Interest Calculator")
    print("4. Compound Interest Calculator with Maturity")
    print("5. Income Tax Calculator")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        simple_interest()
    elif choice == '2':
        simple_interest_with_maturity()
    elif choice == '3':
        compound_interest()
    elif choice == '4':
        compound_interest_with_maturity()
    elif choice == '5':
        income_tax_calculator()
    elif choice == '6':
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
