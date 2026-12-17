# test_blocknftdiffusion.py
"""
Tests for BlockNFTDiffusion module.
"""

import unittest
from blocknftdiffusion import BlockNFTDiffusion

class TestBlockNFTDiffusion(unittest.TestCase):
    """Test cases for BlockNFTDiffusion class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTDiffusion()
        self.assertIsInstance(instance, BlockNFTDiffusion)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTDiffusion()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
