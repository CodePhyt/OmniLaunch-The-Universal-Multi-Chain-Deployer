#!/usr/bin/env python3
"""
Network Connection Test Script
Tests connectivity to various blockchain networks
"""

import sys
import os
from typing import Dict, Tuple

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_evm_connection(rpc_url: str, network_name: str) -> Tuple[bool, str]:
    """Test connection to an EVM network"""
    try:
        from web3 import Web3
        
        w3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs={'timeout': 10}))
        
        if not w3.is_connected():
            return False, "Connection failed"
        
        chain_id = w3.eth.chain_id
        block_number = w3.eth.block_number
        return True, f"Chain ID: {chain_id}, Latest Block: {block_number}"
    except Exception as e:
        return False, str(e)


def test_solana_connection(rpc_url: str) -> Tuple[bool, str]:
    """Test connection to Solana network"""
    try:
        from solana.rpc.api import Client
        from solana.rpc.commitment import Confirmed
        
        client = Client(rpc_url, commitment=Confirmed)
        
        # Get version to test connection
        version = client.get_version()
        if version.value:
            slot = client.get_slot(commitment=Confirmed)
            return True, f"Slot: {slot.value}, Version: {version.value.get('solana-core', 'N/A')}"
        return False, "Failed to get version"
    except Exception as e:
        return False, str(e)


def main():
    """Test connections to all networks"""
    print("=" * 60)
    print("OmniLaunch CLI - Network Connection Test")
    print("=" * 60)
    print()
    
    networks = {
        "Ethereum": ("https://eth.llamarpc.com", "evm"),
        "BSC": ("https://bsc-dataseed.binance.org", "evm"),
        "Polygon": ("https://polygon-rpc.com", "evm"),
        "Solana": ("https://api.mainnet-beta.solana.com", "solana"),
    }
    
    results = []
    
    for name, (rpc_url, network_type) in networks.items():
        print(f"Testing {name}...", end=" ")
        
        if network_type == "evm":
            success, message = test_evm_connection(rpc_url, name)
        else:
            success, message = test_solana_connection(rpc_url)
        
        if success:
            print(f"✅ Connected")
            print(f"   {message}")
        else:
            print(f"❌ Failed")
            print(f"   Error: {message}")
        
        results.append((name, success))
        print()
    
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    for name, success in results:
        status = "✅" if success else "❌"
        print(f"{status} {name}")
    
    successful = sum(1 for _, success in results if success)
    total = len(results)
    
    print(f"\n{successful}/{total} networks connected successfully")
    
    if successful == total:
        print("🎉 All networks are accessible!")
        return 0
    else:
        print("⚠️  Some networks are not accessible. This might be due to:")
        print("   - Network connectivity issues")
        print("   - RPC endpoint downtime")
        print("   - Firewall restrictions")
        return 1


if __name__ == "__main__":
    sys.exit(main())
