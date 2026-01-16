#!/usr/bin/env python3
"""
Example script showing how to use OmniLaunch CLI programmatically
This is a reference implementation for developers who want to integrate
OmniLaunch functionality into their own scripts.
"""

import os
import sys
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.evm_engine import EVMEngine
from core.solana_engine import SolanaEngine
from utils.metadata_uploader import MetadataUploader

# Load environment variables
load_dotenv()


def example_evm_deployment():
    """Example: Deploy ERC20 token on EVM chain"""
    
    # Get private key from environment
    private_key = os.getenv("EVM_PRIVATE_KEY")
    if not private_key:
        print("Error: EVM_PRIVATE_KEY not set in .env file")
        return
    
    # Initialize engine (using Ethereum testnet as example)
    rpc_url = os.getenv("ETHEREUM_RPC_URL", "https://eth.llamarpc.com")
    engine = EVMEngine(rpc_url, private_key)
    
    # Get explorer API key for verification
    explorer_api_key = os.getenv("ETHERSCAN_API_KEY")
    
    print(f"Connected to {engine.chain_name}")
    print(f"Wallet: {engine.from_address}")
    
    # Deploy token
    try:
        result = engine.deploy_token(
            name="Example Token",
            symbol="EXT",
            initial_supply=1000000 * 10**18,  # 1M tokens
            tax_rate=0,  # No tax
            tax_recipient=None,
            minting_enabled=False,
            burning_enabled=True,
            verify=True,
            explorer_api_key=explorer_api_key
        )
        
        print("\n✅ Deployment Successful!")
        print(f"Contract Address: {result['contract_address']}")
        print(f"Transaction Hash: {result['transaction_hash']}")
        print(f"Explorer: {result['explorer_url']['contract']}")
        
    except Exception as e:
        print(f"❌ Deployment failed: {e}")


def example_solana_deployment():
    """Example: Deploy SPL token on Solana"""
    
    # Get private key from environment
    private_key = os.getenv("SOLANA_PRIVATE_KEY")
    if not private_key:
        print("Error: SOLANA_PRIVATE_KEY not set in .env file")
        return
    
    # Initialize engine
    rpc_url = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")
    engine = SolanaEngine(rpc_url, private_key)
    
    print(f"Connected to Solana: {rpc_url}")
    print(f"Wallet: {engine.wallet_pubkey}")
    
    # Deploy token
    try:
        result = engine.deploy_token(
            name="Example Solana Token",
            symbol="ESOL",
            decimals=9,
            initial_supply=1000000 * 10**9,  # 1M tokens
            metadata_uri=None,  # Can be IPFS URI
            revoke_mint_authority=True,  # Recommended for security
        )
        
        print("\n✅ Deployment Successful!")
        print(f"Mint Address: {result['mint_address']}")
        print(f"Transaction Signature: {result['transaction_signature']}")
        print(f"Explorer: {result['explorer_url']}")
        
    except Exception as e:
        print(f"❌ Deployment failed: {e}")


def example_metadata_upload():
    """Example: Upload metadata to IPFS via Pinata"""
    
    pinata_api_key = os.getenv("PINATA_API_KEY")
    pinata_secret = os.getenv("PINATA_SECRET_KEY")
    
    if not pinata_api_key or not pinata_secret:
        print("Error: Pinata API keys not set in .env file")
        return
    
    uploader = MetadataUploader(pinata_api_key, pinata_secret)
    
    metadata_uri = uploader.upload_metadata(
        name="My Token",
        symbol="MTK",
        description="This is my awesome token!",
        image_uri="https://example.com/token-logo.png",
        decimals=18
    )
    
    if metadata_uri:
        print(f"✅ Metadata uploaded: {metadata_uri}")
    else:
        print("❌ Metadata upload failed")


if __name__ == "__main__":
    print("=" * 60)
    print("OmniLaunch CLI - Programmatic Usage Examples")
    print("=" * 60)
    print()
    
    print("⚠️  WARNING: These examples will deploy real tokens on real networks!")
    print("⚠️  Make sure you're using testnet or have proper funding.")
    print()
    
    choice = input("Choose an example:\n1. EVM Deployment\n2. Solana Deployment\n3. Metadata Upload\nChoice: ")
    
    if choice == "1":
        example_evm_deployment()
    elif choice == "2":
        example_solana_deployment()
    elif choice == "3":
        example_metadata_upload()
    else:
        print("Invalid choice")
