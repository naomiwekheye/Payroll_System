"""
Unit tests for the Payroll Module.
"""

import unittest

from modules.payroll import totaldeduction


class TestPayrollModule(unittest.TestCase):

    def test_example(self):
        """Example test case."""
        self.assertIsNotNone(totaldeduction(0))


if __name__ == "__main__":
    unittest.main()
