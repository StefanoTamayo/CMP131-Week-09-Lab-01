#Stefano Tamayo
#CMP-131
#Week 9
#Lab 1
#Future Value Calculator
# 12/10/26


def futureValue(present_value, monthly_rate_decimal, months):
    future_val = present_value * (1 + monthly_rate_decimal) ** months
    return future_val


def main():
    print("Savings Account Future Value Calculator")
    print()

    present_value = float(input("Enter the account's present value: $"))
    while present_value < 0:
        print("Error: Present value cannot be negative.")
        present_value = float(input("Enter the account's present value: $"))

    monthly_rate_pct = float(input("Enter the monthly interest rate (%): "))
    while monthly_rate_pct < 0:
        print("Error: Monthly interest rate cannot be negative.")
        monthly_rate_pct = float(input("Enter the monthly interest rate (%): "))

    months = int(input("Enter the number of months: "))
    while months <= 0:
        print("Error: Number of months must be greater than zero.")
        months = int(input("Enter the number of months: "))

    monthly_rate_decimal = monthly_rate_pct / 100

    future_val = futureValue(present_value, monthly_rate_decimal, months)

    print()
    print("Account Summary")
    print("---------------")
    print(f"Present Value: ${present_value:.2f}")
    print(f"Monthly Interest Rate: {monthly_rate_pct}%")
    print(f"Number of Months: {months}")
    print(f"Future Value: ${future_val:.2f}")

main()