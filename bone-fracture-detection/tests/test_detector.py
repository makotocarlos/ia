import unittest
from src.inference.fracture_detector import FractureDetector

class TestFractureDetector(unittest.TestCase):

    def setUp(self):
        self.detector = FractureDetector()
        self.detector.load_model('path/to/pretrained/model')

    def test_detect_fracture(self):
        image_path = 'data/sample_images/sample_image.jpg'
        result = self.detector.detect_fracture(image_path)
        self.assertIsInstance(result, dict)
        self.assertIn('fracture_detected', result)
        self.assertIn('confidence', result)

    def test_get_results(self):
        image_path = 'data/sample_images/sample_image.jpg'
        self.detector.detect_fracture(image_path)
        results = self.detector.get_results()
        self.assertIsInstance(results, dict)
        self.assertIn('fracture_detected', results)
        self.assertIn('confidence', results)

if __name__ == '__main__':
    unittest.main()