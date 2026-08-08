# Payroll Management System

A Python application that calculates employee payroll information, including statutory deductions and net salary, and generates a payslip.

## Features

- Calculate PAYE Tax
- Calculate NHIF Levy
- Calculate NSSF Deduction
- Calculate Housing Levy
- Calculate Net Salary
- Generate Employee Payslip

## Project Structure

```text
Payroll-Management-System/
│
├── README.md
├── CONTRIBUTING.md
├── GITHUB_GUIDE.md
├── requirements.txt
├── main.py
│
├── modules/
│   ├── __init__.py
│   ├── tax.py
│   ├── nhif.py
│   ├── nssf.py
│   ├── housing_levy.py
│   └── payroll.py
│
├── docs/
│   ├── README.md
│   ├── tax/
│   │   ├── flowchart.png
│   │   └── pseudocode.md
│   ├── nhif/
│   │   ├── flowchart.png
│   │   └── pseudocode.md
│   ├── nssf/
│   │   ├── flowchart.png
│   │   └── pseudocode.md
│   ├── housing_levy/
│   │   ├── flowchart.png
│   │   └── pseudocode.md
│   └── payroll/
│       ├── flowchart.png
│       └── pseudocode.md
│
├── tests/
│   ├── __init__.py
│   ├── test_tax.py
│   ├── test_nhif.py
│   ├── test_nssf.py
│   ├── test_housing_levy.py
│   └── test_payroll.py
│
└── utils/
    ├── __init__.py
    └── helpers.py
```

## Requirements

- Python 3.10 or later

## Running the Project

1. Clone the repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd Payroll-Management-System
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Documentation

The `docs/` directory contains the documentation for each module, including:

- Flowcharts
- Pseudocode
