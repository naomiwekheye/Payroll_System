"""
Payroll Management System

Main entry point for the application.
Responsible for collecting user input and displaying payroll information.
"""

from modules.payroll import totaldeduction


def main():
    """Run the Payroll Management System."""

    while True:
        while True:
            try:
                salary = float(input("Enter employee salary: "))
                if salary <= 0:
                    print("Salary must be greater than zero. Please try again.")
                    continue
                break
            except ValueError:
                print("Please enter a valid numeric salary.")

        payroll_information = totaldeduction(salary)

        print("\n" + "=" * 35)
        print("          PAYROLL SUMMARY")
        print("=" * 35)
        for item, amount in payroll_information.items():
            label = item.replace("_", " ").title()
            if isinstance(amount, (int, float)):
                print(f"{label}: Ksh {amount:,.2f}")
            else:
                print(f"{label}: {amount}")
        print("=" * 35)
        print()

        another_employee = input("Calculate payroll for another employee? (y/n): ").strip().lower()
        if another_employee not in {"y", "yes"}:
            break



if __name__ == "__main__":
    main()
