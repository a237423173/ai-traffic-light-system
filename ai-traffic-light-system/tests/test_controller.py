import unittest
from src.controller import TrafficLightController

class TestTrafficLightController(unittest.TestCase):

    def setUp(self):
        self.controller = TrafficLightController()

    def test_adjust_green_light_duration(self):
        self.controller.vehicle_count = 10
        duration = self.controller.adjust_green_light_duration()
        self.assertEqual(duration, 30)  # Assuming 3 seconds per vehicle

        self.controller.vehicle_count = 0
        duration = self.controller.adjust_green_light_duration()
        self.assertEqual(duration, 10)  # Minimum green light duration

    def test_run_cycle(self):
        self.controller.vehicle_count = 5
        self.controller.run_cycle()
        self.assertTrue(self.controller.green_light_active)

    def test_remaining_vehicles_detection(self):
        self.controller.vehicle_count = 8
        remaining_vehicles = self.controller.detect_remaining_vehicles()
        self.assertEqual(remaining_vehicles, 8)

if __name__ == '__main__':
    unittest.main()