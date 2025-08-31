import unittest
from src.ai_model import load_model, detect_vehicles

class TestAIModel(unittest.TestCase):

    def setUp(self):
        self.model = load_model('path/to/pretrained/model')

    def test_vehicle_detection(self):
        test_image = 'path/to/test/image.jpg'
        detected_vehicles = detect_vehicles(self.model, test_image)
        self.assertIsInstance(detected_vehicles, list)
        self.assertGreater(len(detected_vehicles), 0)

    def test_empty_image_detection(self):
        empty_image = 'path/to/empty/image.jpg'
        detected_vehicles = detect_vehicles(self.model, empty_image)
        self.assertEqual(len(detected_vehicles), 0)

if __name__ == '__main__':
    unittest.main()