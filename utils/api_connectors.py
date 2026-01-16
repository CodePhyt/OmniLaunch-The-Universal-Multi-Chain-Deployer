"""
API Connectors for Blockchain Explorers (Etherscan, BscScan, etc.)
"""

import requests
import time
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class ExplorerAPI:
    """Base class for blockchain explorer APIs"""
    
    def __init__(self, api_key: Optional[str] = None, base_url: str = ""):
        """
        Initialize explorer API
        
        Args:
            api_key: API key for the explorer
            base_url: Base URL for the API
        """
        self.api_key = api_key
        self.base_url = base_url
    
    def verify_contract(self, address: str, source_code: str, 
                       contract_name: str, constructor_args: str = "",
                       compiler_version: str = "v0.8.20+commit.a1b79de6",
                       optimization: bool = True) -> bool:
        """
        Verify contract on explorer
        
        Args:
            address: Contract address
            source_code: Contract source code
            contract_name: Contract name
            constructor_args: Constructor arguments (hex encoded)
            compiler_version: Solidity compiler version
            optimization: Whether optimization was enabled
            
        Returns:
            True if verification successful, False otherwise
        """
        raise NotImplementedError("Subclasses must implement verify_contract")


class EtherscanAPI(ExplorerAPI):
    """Etherscan API connector"""
    
    def __init__(self, api_key: Optional[str] = None, network: str = "mainnet"):
        """
        Initialize Etherscan API
        
        Args:
            api_key: Etherscan API key
            network: Network (mainnet, sepolia, etc.)
        """
        base_urls = {
            "mainnet": "https://api.etherscan.io/api",
            "sepolia": "https://api-sepolia.etherscan.io/api",
            "goerli": "https://api-goerli.etherscan.io/api"
        }
        base_url = base_urls.get(network, base_urls["mainnet"])
        super().__init__(api_key, base_url)
        self.network = network
    
    def verify_contract(self, address: str, source_code: str, 
                       contract_name: str, constructor_args: str = "",
                       compiler_version: str = "v0.8.20+commit.a1b79de6",
                       optimization: bool = True) -> bool:
        """
        Verify contract on Etherscan
        """
        if not self.api_key:
            logger.warning("Etherscan API key not provided. Skipping verification.")
            return False
        
        try:
            data = {
                'apikey': self.api_key,
                'module': 'contract',
                'action': 'verifysourcecode',
                'address': address,
                'sourceCode': source_code,
                'codeformat': 'solidity-single-file',
                'contractname': contract_name,
                'compilerversion': compiler_version,
                'optimizationUsed': 1 if optimization else 0,
                'runs': 200 if optimization else 0,
                'constructorArguements': constructor_args
            }
            
            response = requests.post(self.base_url, data=data, timeout=60)
            result = response.json()
            
            if result.get('status') == '1':
                guid = result.get('result')
                logger.info(f"Verification submitted. GUID: {guid}")
                
                # Poll for verification status
                for _ in range(30):  # Wait up to 5 minutes
                    time.sleep(10)
                    status_response = requests.get(
                        self.base_url,
                        params={
                            'apikey': self.api_key,
                            'module': 'contract',
                            'action': 'checkverifystatus',
                            'guid': guid
                        },
                        timeout=30
                    )
                    status_result = status_response.json()
                    
                    if status_result.get('status') == '1':
                        logger.info("Contract verified successfully!")
                        return True
                    elif 'Error' in status_result.get('result', ''):
                        logger.error(f"Verification error: {status_result['result']}")
                        return False
                
                logger.warning("Verification timeout. Check manually on Etherscan.")
                return False
            else:
                logger.error(f"Verification submission failed: {result.get('message', 'Unknown error')}")
                return False
        except Exception as e:
            logger.error(f"Error verifying contract on Etherscan: {e}")
            return False


class BscScanAPI(ExplorerAPI):
    """BscScan API connector"""
    
    def __init__(self, api_key: Optional[str] = None, network: str = "mainnet"):
        """
        Initialize BscScan API
        
        Args:
            api_key: BscScan API key
            network: Network (mainnet, testnet)
        """
        base_urls = {
            "mainnet": "https://api.bscscan.com/api",
            "testnet": "https://api-testnet.bscscan.com/api"
        }
        base_url = base_urls.get(network, base_urls["mainnet"])
        super().__init__(api_key, base_url)
        self.network = network
    
    def verify_contract(self, address: str, source_code: str, 
                       contract_name: str, constructor_args: str = "",
                       compiler_version: str = "v0.8.20+commit.a1b79de6",
                       optimization: bool = True) -> bool:
        """
        Verify contract on BscScan (same API format as Etherscan)
        """
        if not self.api_key:
            logger.warning("BscScan API key not provided. Skipping verification.")
            return False
        
        # BscScan uses the same API format as Etherscan
        etherscan_api = EtherscanAPI(self.api_key, "mainnet")
        etherscan_api.base_url = self.base_url
        return etherscan_api.verify_contract(
            address, source_code, contract_name, constructor_args,
            compiler_version, optimization
        )
