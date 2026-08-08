"""
Unit tests for the Housing Levy Module.
"""

import unittest

from modules.housing_levy import calculate_housinglevy


class TestHousingLevyModule(unittest.TestCase):

    def test_calculate_housinglevy(self):
        """Example test case."""
        self.assertEqual(calculate_housinglevy(0), 0)
        self.assertEqual(calculate_housinglevy(20000), 500)
        self.assertEqual(calculate_housinglevy(30000), 750)
        self.assertEqual(calculate_housinglevy(40000), 1000)
        self.assertEqual(calculate_housinglevy(50000), 1250)


if __name__ == "__main__":
    unittest.main()
