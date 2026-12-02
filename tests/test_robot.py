import unittest

from robot.app import status
from robot.navigation import drive_square


class RobotTests(unittest.TestCase):
    def test_api_status(self):
        self.assertEqual(status()["status"], "ok")

    def test_api_system(self):
        self.assertEqual(status()["system"], "autonomous-robot")

    def test_square_distance(self):
        self.assertAlmostEqual(drive_square()["distance"], 1.0, places=4)

    def test_return_to_origin(self):
        self.assertLess(drive_square()["return_error"], 0.02)

    def test_four_sides(self):
        self.assertEqual(drive_square()["sides"], 4)

    def test_invalid_side(self):
        with self.assertRaises(ValueError):
            drive_square(side=-1)

    def test_invalid_step(self):
        with self.assertRaises(ValueError):
            drive_square(dt=0)


if __name__ == "__main__":
    unittest.main()
