"""
Tests for siren detector model
"""

import unittest
import torch
from src.models.siren_detector import SirenDetector


class TestSirenDetector(unittest.TestCase):
    """Test cases for SirenDetector model"""
    
    def setUp(self):
        self.model = SirenDetector(num_classes=4, input_channels=1)
    
    def test_model_initialization(self):
        """Test model initialization"""
        self.assertIsNotNone(self.model)
        self.assertEqual(self.model.num_classes, 4)
    
    def test_forward_pass(self):
        """Test forward pass with dummy input"""
        batch_size = 2
        dummy_input = torch.randn(batch_size, 1, 128, 128)  # (B, C, H, W)
        output = self.model(dummy_input)
        self.assertEqual(output.shape[0], batch_size)
        self.assertEqual(output.shape[1], 4)


if __name__ == "__main__":
    unittest.main()




