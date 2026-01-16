"""
Metadata Upload Utilities for Token Metadata
"""

import json
import requests
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class MetadataUploader:
    """Handles metadata upload for token information"""
    
    PINATA_API_URL = "https://api.pinata.cloud"
    
    def __init__(self, pinata_api_key: Optional[str] = None, pinata_secret_key: Optional[str] = None):
        """
        Initialize metadata uploader
        
        Args:
            pinata_api_key: Pinata API key (optional)
            pinata_secret_key: Pinata secret key (optional)
        """
        self.pinata_api_key = pinata_api_key
        self.pinata_secret_key = pinata_secret_key
    
    def create_metadata_json(self, name: str, symbol: str, description: str, 
                            image_uri: str, decimals: int = 18) -> Dict[str, Any]:
        """
        Create standard metadata JSON structure
        
        Args:
            name: Token name
            symbol: Token symbol
            description: Token description
            image_uri: Image URI (IPFS, HTTPS, etc.)
            decimals: Token decimals
            
        Returns:
            Metadata dictionary
        """
        metadata = {
            "name": name,
            "symbol": symbol,
            "description": description,
            "image": image_uri,
            "decimals": decimals,
            "properties": {
                "files": [
                    {
                        "uri": image_uri,
                        "type": "image/png"
                    }
                ]
            }
        }
        return metadata
    
    def upload_to_pinata(self, metadata: Dict[str, Any]) -> Optional[str]:
        """
        Upload metadata JSON to Pinata IPFS
        
        Args:
            metadata: Metadata dictionary
            
        Returns:
            IPFS hash/URI if successful, None otherwise
        """
        if not self.pinata_api_key or not self.pinata_secret_key:
            logger.warning("Pinata credentials not provided. Skipping upload.")
            return None
        
        try:
            headers = {
                'pinata_api_key': self.pinata_api_key,
                'pinata_secret_api_key': self.pinata_secret_key,
                'Content-Type': 'application/json'
            }
            
            data = {
                'pinataOptions': {
                    'cidVersion': 1
                },
                'pinataContent': metadata
            }
            
            response = requests.post(
                f"{self.PINATA_API_URL}/pinning/pinJSONToIPFS",
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                ipfs_hash = response.json().get('IpfsHash')
                return f"ipfs://{ipfs_hash}"
            else:
                logger.error(f"Pinata upload failed: {response.text}")
                return None
        except Exception as e:
            logger.error(f"Error uploading to Pinata: {e}")
            return None
    
    def upload_metadata(self, name: str, symbol: str, description: str, 
                       image_uri: str, decimals: int = 18) -> Optional[str]:
        """
        Create and upload metadata
        
        Args:
            name: Token name
            symbol: Token symbol
            description: Token description
            image_uri: Image URI
            decimals: Token decimals
            
        Returns:
            Metadata URI if uploaded, None otherwise
        """
        metadata = self.create_metadata_json(name, symbol, description, image_uri, decimals)
        
        if self.pinata_api_key and self.pinata_secret_key:
            return self.upload_to_pinata(metadata)
        
        # Return JSON as string if no upload service available
        logger.info("No upload service configured. Returning metadata JSON.")
        return json.dumps(metadata)
