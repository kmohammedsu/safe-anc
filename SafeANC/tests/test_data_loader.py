"""
Tests for data loading functionality
"""

import unittest
import torch
from pathlib import Path
from src.data.loader import AudioLoader


class TestAudioLoader(unittest.TestCase):
    """Test cases for AudioLoader"""
    
    def setUp(self):
        self.loader = AudioLoader(data_dir="data/raw", sample_rate=16000)
    
    def test_loader_initialization(self):
        """Test AudioLoader initialization"""
        self.assertIsNotNone(self.loader)
        self.assertEqual(self.loader.sample_rate, 16000)
    
    # TODO: Add more test cases
    # def test_load_audio(self):
    #     """Test audio file loading"""
    #     pass
    
    # def test_get_file_list(self):
    #     """Test file list retrieval"""
    #     pass


if __name__ == "__main__":
    unittest.main()




