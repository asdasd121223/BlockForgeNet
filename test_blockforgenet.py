# test_blockforgenet.py
"""
Tests for BlockForgeNet module.
"""

import unittest
from blockforgenet import BlockForgeNet

class TestBlockForgeNet(unittest.TestCase):
    """Test cases for BlockForgeNet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockForgeNet()
        self.assertIsInstance(instance, BlockForgeNet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockForgeNet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
