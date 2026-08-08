"""
Unit tests for the NSSF Levy Module.
"""

import unittest

from modules.nssf import calculate_nssflevy


class TestNSSFModule(unittest.TestCase):

    def test_example(self):
        """Example test case."""
        self.assertEqual(calculate_nssflevy(0), 0)


if __name__ == "__main__":
    unittest.main()
