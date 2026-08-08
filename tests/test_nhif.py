


"""
Unit tests for the NHIF Levy Module.
"""

import unittest
from modules.nhif import calculate_nhiflevy


class TestNHIFModule(unittest.TestCase):

    def test_salary_below_20000(self):
        self.assertEqual(calculate_nhiflevy(18000), 300)
        self.assertEqual(calculate_nhiflevy(20000), 300)

    def test_salary_between_20001_and_80000(self):
        self.assertEqual(calculate_nhiflevy(25000), 500)
        self.assertEqual(calculate_nhiflevy(80000), 500)

    def test_salary_between_80001_and_120000(self):
        self.assertEqual(calculate_nhiflevy(90000), 1200)
        self.assertEqual(calculate_nhiflevy(120000), 1200)

    def test_salary_between_120001_and_200000(self):
        self.assertEqual(calculate_nhiflevy(150000), 1800)
        self.assertEqual(calculate_nhiflevy(200000), 1800)

    def test_salary_between_200001_and_250000(self):
        self.assertEqual(calculate_nhiflevy(225000), 2500)
        self.assertEqual(calculate_nhiflevy(250000), 2500)

    def test_salary_between_250001_and_500000(self):
        self.assertEqual(calculate_nhiflevy(300000), 4500)
        self.assertEqual(calculate_nhiflevy(500000), 4500)

    def test_salary_between_500001_and_1000000(self):
        self.assertEqual(calculate_nhiflevy(750000), 7500)
        self.assertEqual(calculate_nhiflevy(1000000), 7500)

    def test_salary_above_1000000(self):
        self.assertEqual(calculate_nhiflevy(1200000), 9000)


if __name__ == "__main__":
    unittest.main()