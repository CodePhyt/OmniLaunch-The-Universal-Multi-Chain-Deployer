"""
Tests for utility modules
"""

import unittest
from unittest.mock import Mock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.metadata_uploader import MetadataUploader
from utils.api_connectors import EtherscanAPI, BscScanAPI


class TestMetadataUploader(unittest.TestCase):
    """Test cases for metadata uploader"""
    
    def test_metadata_json_creation(self):
        """Test metadata JSON structure creation"""
        uploader = MetadataUploader()
        
        metadata = uploader.create_metadata_json(
            name="Test Token",
            symbol="TEST",
            description="Test description",
            image_uri="https://example.com/image.png",
            decimals=18
        )
        
        self.assertEqual(metadata["name"], "Test Token")
        self.assertEqual(metadata["symbol"], "TEST")
        self.assertEqual(metadata["description"], "Test description")
        self.assertEqual(metadata["image"], "https://example.com/image.png")
        self.assertEqual(metadata["decimals"], 18)
    
    @patch('utils.metadata_uploader.requests.post')
    def test_pinata_upload(self, mock_post):
        """Test Pinata IPFS upload"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"IpfsHash": "QmTestHash123"}
        mock_post.return_value = mock_response
        
        uploader = MetadataUploader("test_key", "test_secret")
        metadata = uploader.create_metadata_json(
            name="Test", symbol="T", description="Test", image_uri="https://example.com/img.png"
        )
        
        result = uploader.upload_to_pinata(metadata)
        
        self.assertIsNotNone(result)
        self.assertIn("ipfs://", result)
        mock_post.assert_called_once()


class TestAPIConnectors(unittest.TestCase):
    """Test cases for API connectors"""
    
    def test_etherscan_api_init(self):
        """Test Etherscan API initialization"""
        api = EtherscanAPI("test_key", "mainnet")
        self.assertEqual(api.api_key, "test_key")
        self.assertEqual(api.network, "mainnet")
    
    def test_bscscan_api_init(self):
        """Test BscScan API initialization"""
        api = BscScanAPI("test_key", "mainnet")
        self.assertEqual(api.api_key, "test_key")
        self.assertEqual(api.network, "mainnet")


if __name__ == '__main__':
    unittest.main()
