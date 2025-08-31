import unittest
from src.sensors import generate_vehicle_count

class TestSensors(unittest.TestCase):

    def test_generate_vehicle_count(self):
        # Test that the vehicle count is within expected range
        for _ in range(100):  # Run the test multiple times
            count = generate_vehicle_count()
            self.assertGreaterEqual(count, 0)
            self.assertLessEqual(count, 10)  # Assuming max 10 vehicles for simulation

if __name__ == '__main__':
    unittest.main()