"""
Unit tests for the Tax Module.
"""

import unittest

from modules.tax import calculate_tax


class TestTaxModule(unittest.TestCase):

    def test_example(self):
        """Example test case."""
        self.assertEqual(calculate_tax(0), 0)


if __name__ == "__main__":
    unittest.main()
