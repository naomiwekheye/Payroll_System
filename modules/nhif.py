"""
NHIF Levy Module

Author: Hilda Mukami
"""

def calculate_nhiflevy(salary):
    """
    Calculate NHIF levy.

    Args:
        salary (float): Employee salary.

    Returns:
        float: NHIF levy.
    """

    if salary <= 20000:
        return 300
    elif salary <= 80000:
        return 500
    elif salary <= 120000:
        return 1200
    elif salary <= 200000:
        return 1800
    elif salary <= 250000:
        return 2500
    elif salary <= 500000:
        return 4500
    elif salary <= 1000000:
        return 7500
    else:
        return 9000

