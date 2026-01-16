"""
EVM Engine for deploying tokens on EVM-compatible chains
"""

import os
import json
import logging
from typing import Optional, Dict, Any, Tuple
from web3 import Web3
from web3.middleware import geth_poa_middleware
from eth_account import Account
from solcx import compile_source, set_solc_version
from utils.gas_estimator import GasEstimator
from utils.api_connectors import EtherscanAPI, BscScanAPI

logger = logging.getLogger(__name__)


class EVMEngine:
    """Engine for deploying ERC20 tokens on EVM-compatible chains"""
    
    CHAIN_NAMES = {
        1: "Ethereum Mainnet",
        56: "Binance Smart Chain",
        137: "Polygon",
        42161: "Arbitrum One",
        43114: "Avalanche C-Chain",
        8453: "Base",
        10: "Optimism"
    }
    
    EXPLORER_APIS = {
        1: EtherscanAPI,
        56: BscScanAPI,
        137: EtherscanAPI,  # Polygon uses Etherscan API format
        42161: EtherscanAPI,  # Arbitrum uses Etherscan API format
        43114: EtherscanAPI,  # Avalanche uses Etherscan API format
        8453: EtherscanAPI,  # Base uses Etherscan API format
        10: EtherscanAPI  # Optimism uses Etherscan API format
    }
    
    def __init__(self, rpc_url: str, private_key: Optional[str] = None):
        """
        Initialize EVM Engine
        
        Args:
            rpc_url: RPC URL for the EVM chain
            private_key: Private key (can be None if using from_address)
        """
        self.rpc_url = rpc_url
        self.web3 = Web3(Web3.HTTPProvider(rpc_url))
        
        # Add PoA middleware for chains like BSC, Polygon
        try:
            self.web3.middleware_onion.inject(geth_poa_middleware, layer=0)
        except:
            pass
        
        if not self.web3.is_connected():
            raise ConnectionError(f"Failed to connect to RPC: {rpc_url}")
        
        self.private_key = private_key
        if private_key:
            self.account = Account.from_key(private_key)
            self.from_address = self.account.address
        else:
            self.account = None
            self.from_address = None
        
        self.chain_id = self.web3.eth.chain_id
        self.chain_name = self.CHAIN_NAMES.get(self.chain_id, f"Chain {self.chain_id}")
        
        logger.info(f"Connected to {self.chain_name} (Chain ID: {self.chain_id})")
    
    def compile_contract(self, source_code: str, solc_version: str = "0.8.20") -> Dict[str, Any]:
        """
        Compile Solidity contract
        
        Args:
            source_code: Solidity source code
            solc_version: Solidity compiler version
            
        Returns:
            Compiled contract bytecode and ABI
        """
        try:
            set_solc_version(solc_version)
            compiled = compile_source(
                source_code,
                output_values=['abi', 'bin'],
                solc_version=solc_version
            )
            
            contract_interface = list(compiled.values())[0]
            return {
                'bytecode': contract_interface['bin'],
                'abi': contract_interface['abi']
            }
        except Exception as e:
            logger.error(f"Compilation failed: {e}")
            raise
    
    def load_contract_template(self) -> str:
        """Load the ERC20 contract template"""
        # Try standalone version first (no OpenZeppelin dependencies)
        standalone_path = os.path.join(os.path.dirname(__file__), '..', 'contracts', 'ERC20Standalone.sol')
        template_path = os.path.join(os.path.dirname(__file__), '..', 'contracts', 'ERC20Template.sol')
        
        # Prefer standalone version
        if os.path.exists(standalone_path):
            with open(standalone_path, 'r') as f:
                return f.read()
        elif os.path.exists(template_path):
            with open(template_path, 'r') as f:
                return f.read()
        else:
            raise FileNotFoundError("Contract template not found")
    
    def deploy_token(
        self,
        name: str,
        symbol: str,
        initial_supply: int,
        tax_rate: int = 0,
        tax_recipient: Optional[str] = None,
        minting_enabled: bool = False,
        burning_enabled: bool = False,
        owner_address: Optional[str] = None,
        verify: bool = True,
        explorer_api_key: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Deploy ERC20 token
        
        Args:
            name: Token name
            symbol: Token symbol
            initial_supply: Initial supply
            tax_rate: Tax rate in basis points (100 = 1%)
            tax_recipient: Tax recipient address (defaults to owner)
            minting_enabled: Whether minting is enabled
            burning_enabled: Whether burning is enabled
            owner_address: Owner address (defaults to deployer)
            verify: Whether to verify contract on explorer
            explorer_api_key: API key for explorer verification
            
        Returns:
            Dictionary with contract address, transaction hash, and deployment info
        """
        if not self.from_address:
            raise ValueError("No private key provided. Cannot deploy contract.")
        
        if owner_address is None:
            owner_address = self.from_address
        
        if tax_recipient is None:
            tax_recipient = owner_address
        
        # Load and compile contract
        source_code = self.load_contract_template()
        compiled = self.compile_contract(source_code)
        
        # Create contract instance
        contract = self.web3.eth.contract(abi=compiled['abi'], bytecode=compiled['bytecode'])
        
        # Build constructor transaction
        constructor = contract.constructor(
            name, symbol, initial_supply, tax_rate, tax_recipient,
            minting_enabled, burning_enabled, owner_address
        )
        
        # Estimate gas
        try:
            gas_estimate = constructor.estimate_gas({'from': self.from_address})
            gas_limit = int(gas_estimate * 1.2)  # Add 20% buffer
        except Exception as e:
            logger.warning(f"Gas estimation failed: {e}. Using default.")
            gas_limit = 2000000
        
        # Get gas parameters
        gas_params = GasEstimator.estimate_evm_gas(self.web3, {'gas': gas_limit})
        tx_params = GasEstimator.get_evm_transaction_params(
            self.web3, self.from_address, {**gas_params, 'gas': gas_limit}
        )
        
        # Build transaction
        transaction = constructor.build_transaction(tx_params)
        
        # Sign and send transaction
        signed_txn = self.web3.eth.account.sign_transaction(transaction, self.private_key)
        tx_hash = self.web3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        logger.info(f"Transaction sent: {tx_hash.hex()}")
        
        # Wait for receipt
        receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash, timeout=300)
        
        if receipt.status != 1:
            raise Exception("Transaction failed!")
        
        contract_address = receipt.contractAddress
        
        result = {
            'contract_address': contract_address,
            'transaction_hash': tx_hash.hex(),
            'chain_id': self.chain_id,
            'chain_name': self.chain_name,
            'explorer_url': self._get_explorer_url(contract_address, tx_hash.hex())
        }
        
        # Verify contract if requested
        if verify:
            try:
                explorer_api_class = self.EXPLORER_APIS.get(self.chain_id)
                if explorer_api_class and explorer_api_key:
                    explorer_api = explorer_api_class(explorer_api_key)
                    # Extract constructor args from transaction
                    constructor_args_hex = constructor_args[2:] if constructor_args.startswith('0x') else constructor_args
                    verified = explorer_api.verify_contract(
                        contract_address,
                        source_code,
                        'OmniLaunchToken',
                        constructor_args_hex
                    )
                    result['verified'] = verified
                else:
                    logger.warning("Explorer API not available for this chain or API key missing")
                    result['verified'] = False
            except Exception as e:
                logger.error(f"Contract verification failed: {e}")
                result['verified'] = False
        
        return result
    
    def _get_explorer_url(self, address: str, tx_hash: str) -> Dict[str, str]:
        """Get explorer URLs for contract and transaction"""
        explorer_urls = {
            1: {"base": "https://etherscan.io", "name": "Etherscan"},
            56: {"base": "https://bscscan.com", "name": "BscScan"},
            137: {"base": "https://polygonscan.com", "name": "PolygonScan"},
            42161: {"base": "https://arbiscan.io", "name": "Arbiscan"},
            43114: {"base": "https://snowtrace.io", "name": "Snowtrace"},
            8453: {"base": "https://basescan.org", "name": "BaseScan"},
            10: {"base": "https://optimistic.etherscan.io", "name": "OptimisticEtherscan"}
        }
        
        explorer = explorer_urls.get(self.chain_id, {})
        base_url = explorer.get("base", "")
        
        if base_url:
            return {
                "contract": f"{base_url}/address/{address}",
                "transaction": f"{base_url}/tx/{tx_hash}",
                "name": explorer.get("name", "Explorer")
            }
        return {"contract": "", "transaction": "", "name": ""}
    
    def get_balance(self, address: Optional[str] = None) -> int:
        """Get ETH/BNB balance of address"""
        if address is None:
            address = self.from_address
        return self.web3.eth.get_balance(address)
    
    def get_token_info(self, contract_address: str) -> Dict[str, Any]:
        """Get token information from deployed contract"""
        compiled = self.compile_contract(self.load_contract_template())
        contract = self.web3.eth.contract(address=contract_address, abi=compiled['abi'])
        
        return {
            'name': contract.functions.name().call(),
            'symbol': contract.functions.symbol().call(),
            'total_supply': contract.functions.totalSupply().call(),
            'decimals': contract.functions.decimals().call(),
            'tax_rate': contract.functions.taxRate().call(),
            'tax_recipient': contract.functions.taxRecipient().call(),
            'minting_enabled': contract.functions.mintingEnabled().call(),
            'burning_enabled': contract.functions.burningEnabled().call()
        }
