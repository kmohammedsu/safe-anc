"""
Tests for ANC engine model
"""

import unittest
import torch
from src.models.anc_engine import ANCEngine


class TestANCEngine(unittest.TestCase):
    """Test cases for ANCEngine model"""
    
    def setUp(self):
        self.model = ANCEngine(input_size=128, hidden_size=256)
    
    def test_model_initialization(self):
        """Test model initialization"""
        self.assertIsNotNone(self.model)
        self.assertEqual(self.model.hidden_size, 256)
    
    def test_forward_pass(self):
        """Test forward pass with dummy input"""
        batch_size = 2
        seq_length = 100
        dummy_input = torch.randn(batch_size, seq_length, 128)
        output = self.model(dummy_input)
        self.assertEqual(output.shape, dummy_input.shape)


if __name__ == "__main__":
    unittest.main()




