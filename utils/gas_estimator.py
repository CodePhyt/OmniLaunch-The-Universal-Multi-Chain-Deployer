"""
Gas Estimation Utilities for EVM and Solana Networks
"""

from typing import Optional, Dict, Any
from web3 import Web3
from eth_utils import to_wei
import logging

logger = logging.getLogger(__name__)


class GasEstimator:
    """Handles gas estimation for EVM chains (EIP-1559) and Solana priority fees"""
    
    @staticmethod
    def estimate_evm_gas(web3: Web3, contract_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Estimate gas for EVM transaction using EIP-1559
        
        Args:
            web3: Web3 instance
            contract_data: Contract deployment data
            
        Returns:
            Dictionary with maxFeePerGas, maxPriorityFeePerGas, gas
        """
        try:
            # Get base fee and priority fee
            latest_block = web3.eth.get_block('latest')
            base_fee = latest_block.get('baseFeePerGas', 0)
            
            # Estimate priority fee (tip) - use a safe multiplier
            if base_fee > 0:
                # EIP-1559 chain
                priority_fee_gwei = web3.eth.max_priority_fee
                if priority_fee_gwei is None:
                    # Fallback: use 2 gwei as priority fee
                    priority_fee_gwei = to_wei(2, 'gwei')
                
                max_priority_fee = priority_fee_gwei
                # Base fee + priority fee with 20% buffer
                max_fee_per_gas = int(base_fee * 1.2) + max_priority_fee
            else:
                # Legacy chain (pre-EIP-1559)
                gas_price = web3.eth.gas_price
                max_fee_per_gas = int(gas_price * 1.2)
                max_priority_fee = to_wei(1, 'gwei')
            
            # Estimate gas for deployment
            try:
                gas_estimate = web3.eth.estimate_gas(contract_data)
                # Add 20% buffer
                gas_limit = int(gas_estimate * 1.2)
            except Exception as e:
                logger.warning(f"Could not estimate gas: {e}. Using default 2000000")
                gas_limit = 2000000
            
            return {
                'maxFeePerGas': max_fee_per_gas,
                'maxPriorityFeePerGas': max_priority_fee,
                'gas': gas_limit
            }
        except Exception as e:
            logger.error(f"Gas estimation failed: {e}")
            # Return safe defaults
            return {
                'maxFeePerGas': to_wei(50, 'gwei'),
                'maxPriorityFeePerGas': to_wei(2, 'gwei'),
                'gas': 2000000
            }
    
    @staticmethod
    def get_evm_transaction_params(web3: Web3, from_address: str, gas_params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Build transaction parameters for EVM
        
        Args:
            web3: Web3 instance
            from_address: Sender address
            gas_params: Gas estimation result
            
        Returns:
            Transaction parameters dictionary
        """
        chain_id = web3.eth.chain_id
        
        params = {
            'from': from_address,
            'chainId': chain_id,
            'gas': gas_params['gas'],
            'nonce': web3.eth.get_transaction_count(from_address)
        }
        
        # Use EIP-1559 if maxFeePerGas is present
        if 'maxFeePerGas' in gas_params and gas_params['maxFeePerGas'] > 0:
            params['maxFeePerGas'] = gas_params['maxFeePerGas']
            params['maxPriorityFeePerGas'] = gas_params['maxPriorityFeePerGas']
        else:
            # Legacy gas price
            params['gasPrice'] = web3.eth.gas_price
        
        return params
    
    @staticmethod
    def estimate_solana_priority_fee(compute_units: int = 200000) -> int:
        """
        Estimate Solana priority fee (compute unit price)
        
        Args:
            compute_units: Number of compute units expected
            
        Returns:
            Priority fee in microlamports per compute unit
        """
        # Default to 1000 microlamports per CU (conservative estimate)
        # This can be adjusted based on network congestion
        return 1000
