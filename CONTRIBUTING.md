# Contributing Guide

Thank you for contributing to the Payroll Management System.

## Branches

Each member should work only on their assigned branch.

- `tax-module`
- `nhif-module`
- `nssf-module`
- `housing-levy-module`
- `payroll-module`

> **Do not commit directly to the `main` branch.** All changes should be made on your assigned branch and submitted through a Pull Request.

---

# Task Allocation

## Member 1 – Tax Calculation Module

### Responsibilities

- Develop `modules/tax.py`
- Create the `calculate_tax(salary)` function using the provided tax brackets.
- Create the module documentation:
  - `docs/tax/flowchart.png`
  - `docs/tax/pseudocode.md`
- Write unit tests in `tests/test_tax.py`

---

## Member 2 – NHIF Levy Module

### Responsibilities

- Develop `modules/nhif.py`
- Create the `calculate_nhiflevy(salary)` function using the specified NHIF levy rates.
- Create the module documentation:
  - `docs/nhif/flowchart.png`
  - `docs/nhif/pseudocode.md`
- Write unit tests in `tests/test_nhif.py`

---

## Member 3 – NSSF Levy Module

### Responsibilities

- Develop `modules/nssf.py`
- Create the `calculate_nssflevy(salary)` function using the provided NSSF levy brackets.
- Create the module documentation:
  - `docs/nssf/flowchart.png`
  - `docs/nssf/pseudocode.md`
- Write unit tests in `tests/test_nssf.py`

---

## Member 4 – Housing Levy Module

### Responsibilities

- Develop `modules/housing_levy.py`
- Create the `calculate_housinglevy(salary)` function to calculate **2.5%** of the employee's salary.
- Create the module documentation:
  - `docs/housing_levy/flowchart.png`
  - `docs/housing_levy/pseudocode.md`
- Write unit tests in `tests/test_housing_levy.py`

---

## Member 5 – Main Program & Payroll Integration

### Responsibilities

- Develop `main.py`
- Develop `modules/payroll.py`
- Create the `totaldeduction(salary)` function.
- Integrate all payroll modules.
- Prompt the user to enter a salary.
- Display:
  - PAYE Tax
  - NHIF Levy
  - NSSF Deduction
  - Housing Levy
  - Total Deductions
  - Net Salary (Payslip)
- Create the module documentation:
  - `docs/payroll/flowchart.png`
  - `docs/payroll/pseudocode.md`
- Write unit tests in `tests/test_payroll.py`
- Test the complete application.
- Prepare the final project for submission.

---

# Contribution Checklist

Before submitting your work:

- Complete your assigned module.
- Ensure your code runs without errors.
- Add the required documentation.
- Write and run your unit tests.
- Commit your changes with a meaningful commit message.
- Push your changes to your assigned branch.
- Open a Pull Request for review.
