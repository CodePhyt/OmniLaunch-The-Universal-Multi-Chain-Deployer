"""
Tests for EVM Engine
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.evm_engine import EVMEngine


class TestEVMEngine(unittest.TestCase):
    """Test cases for EVMEngine"""
    
    @patch('core.evm_engine.Web3')
    def test_engine_initialization(self, mock_web3):
        """Test EVM engine initialization"""
        # Mock Web3 connection
        mock_web3_instance = MagicMock()
        mock_web3_instance.is_connected.return_value = True
        mock_web3_instance.eth.chain_id = 1
        mock_web3.return_value = mock_web3_instance
        
        engine = EVMEngine("https://eth.llamarpc.com", "0x" + "1" * 64)
        
        self.assertEqual(engine.chain_id, 1)
        self.assertEqual(engine.chain_name, "Ethereum Mainnet")
    
    @patch('core.evm_engine.Web3')
    def test_connection_failure(self, mock_web3):
        """Test handling of connection failure"""
        mock_web3_instance = MagicMock()
        mock_web3_instance.is_connected.return_value = False
        mock_web3.return_value = mock_web3_instance
        
        with self.assertRaises(ConnectionError):
            EVMEngine("https://invalid-rpc.com", "0x" + "1" * 64)
    
    def test_network_presets(self):
        """Test network preset mappings"""
        # Check that all major networks are mapped
        self.assertIn(1, EVMEngine.CHAIN_NAMES)  # Ethereum
        self.assertIn(56, EVMEngine.CHAIN_NAMES)  # BSC
        self.assertIn(137, EVMEngine.CHAIN_NAMES)  # Polygon
        self.assertIn(42161, EVMEngine.CHAIN_NAMES)  # Arbitrum
    
    @patch('core.evm_engine.Web3')
    def test_balance_check(self, mock_web3):
        """Test balance retrieval"""
        mock_web3_instance = MagicMock()
        mock_web3_instance.is_connected.return_value = True
        mock_web3_instance.eth.chain_id = 1
        mock_web3_instance.eth.get_balance.return_value = 10**18  # 1 ETH
        mock_web3.return_value = mock_web3_instance
        
        engine = EVMEngine("https://eth.llamarpc.com", "0x" + "1" * 64)
        balance = engine.get_balance()
        
        self.assertEqual(balance, 10**18)


class TestGasEstimator(unittest.TestCase):
    """Test cases for gas estimation"""
    
    def test_gas_estimation_structure(self):
        """Test that gas estimation returns expected structure"""
        from utils.gas_estimator import GasEstimator
        
        # This is a basic structure test
        # Actual gas estimation would require a real Web3 connection
        self.assertTrue(hasattr(GasEstimator, 'estimate_evm_gas'))
        self.assertTrue(hasattr(GasEstimator, 'get_evm_transaction_params'))
        self.assertTrue(hasattr(GasEstimator, 'estimate_solana_priority_fee'))


if __name__ == '__main__':
    unittest.main()
