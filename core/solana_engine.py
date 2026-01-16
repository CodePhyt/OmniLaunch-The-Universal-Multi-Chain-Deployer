"""
Solana Engine for deploying SPL tokens on Solana
"""

import os
import json
import base64
from typing import Optional, Dict, Any, List
from solana.rpc.api import Client
from solana.rpc.commitment import Confirmed
from solana.rpc.types import TxOpts
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.system_program import create_account, CreateAccountParams
from solders.rpc.responses import GetTransactionResp
try:
    from spl.token.instructions import (
        create_initialize_mint2_instruction,
        get_associated_token_address,
        create_associated_token_account,
        create_mint_to_instruction,
        create_set_authority_instruction,
        AuthorityType,
        MintLayout
    )
    from spl.token.client import Token
    from spl.token.constants import TOKEN_PROGRAM_ID, ASSOCIATED_TOKEN_PROGRAM_ID
except ImportError:
    # Fallback for older versions
    from spl.token.instructions import (
        create_initialize_mint,
        get_associated_token_address,
        create_associated_token_account,
        create_mint_to,
        create_set_authority,
        AuthorityType,
        MINT_LAYOUT
    )
    TOKEN_PROGRAM_ID = None  # Will be set from constants if available
    ASSOCIATED_TOKEN_PROGRAM_ID = None
    MintLayout = type('MintLayout', (), {'span': 82})()  # Standard mint layout size
# Metaplex metadata support would require additional setup
# For now, we'll create basic SPL tokens without on-chain metadata
import logging

logger = logging.getLogger(__name__)


class SolanaEngine:
    """Engine for deploying SPL tokens on Solana"""
    
    def __init__(self, rpc_url: str = "https://api.mainnet-beta.solana.com", 
                 private_key: Optional[str] = None):
        """
        Initialize Solana Engine
        
        Args:
            rpc_url: Solana RPC URL
            private_key: Private key as base58 string or bytes
        """
        self.rpc_url = rpc_url
        self.client = Client(rpc_url, commitment=Confirmed)
        
        if private_key:
            if isinstance(private_key, str):
                # Try to parse as base58 or JSON array
                try:
                    keypair_bytes = bytes(json.loads(private_key))
                except:
                    # Assume base58
                    from solders.keypair import Keypair
                    keypair_bytes = base64.b58decode(private_key)
                self.keypair = Keypair.from_bytes(keypair_bytes)
            else:
                self.keypair = Keypair.from_bytes(private_key)
        else:
            self.keypair = None
        
        self.wallet_pubkey = self.keypair.pubkey() if self.keypair else None
        
        logger.info(f"Connected to Solana: {rpc_url}")
        if self.wallet_pubkey:
            logger.info(f"Wallet address: {self.wallet_pubkey}")
    
    def create_mint_account(self) -> Keypair:
        """Create a new mint account keypair"""
        return Keypair()
    
    def get_associated_token_address(self, mint: Pubkey, owner: Pubkey) -> Pubkey:
        """Get associated token address for a mint and owner"""
        return get_associated_token_address(owner, mint)
    
    def deploy_token(
        self,
        name: str,
        symbol: str,
        decimals: int = 9,
        initial_supply: int = 0,
        metadata_uri: Optional[str] = None,
        revoke_mint_authority: bool = True,
        metadata_description: Optional[str] = None,
        metadata_image_uri: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Deploy SPL token on Solana
        
        Args:
            name: Token name
            symbol: Token symbol
            decimals: Token decimals (default 9 for Solana)
            initial_supply: Initial supply to mint
            metadata_uri: Metadata URI (IPFS, Arweave, etc.)
            revoke_mint_authority: Whether to revoke mint authority (for security)
            metadata_description: Metadata description
            metadata_image_uri: Metadata image URI
            
        Returns:
            Dictionary with mint address, transaction signature, and deployment info
        """
        if not self.keypair:
            raise ValueError("No private key provided. Cannot deploy token.")
        
        # Create mint account
        mint_keypair = self.create_mint_account()
        mint_pubkey = mint_keypair.pubkey()
        
        # Get rent exemption for mint account
        mint_rent = self.client.get_minimum_balance_for_rent_exemption(MintLayout.span).value
        
        # Build transaction to create and initialize mint
        from solders.transaction import Transaction
        from solders.instruction import Instruction
        from solders.system_program import ID as SYSTEM_PROGRAM_ID
        from spl.token.constants import TOKEN_PROGRAM_ID
        
        transaction = Transaction()
        
        # Create mint account
        create_mint_account_ix = create_account(
            CreateAccountParams(
                from_pubkey=self.wallet_pubkey,
                to_pubkey=mint_pubkey,
                lamports=mint_rent,
                space=MintLayout.span,
                owner=TOKEN_PROGRAM_ID
            )
        )
        transaction.add(create_mint_account_ix)
        
        # Initialize mint - try initialize_mint2 first, fallback to initialize_mint
        try:
            init_mint_ix = create_initialize_mint2_instruction(
                mint=mint_pubkey,
                decimals=decimals,
                mint_authority=self.wallet_pubkey,
                freeze_authority=self.wallet_pubkey
            )
        except (NameError, AttributeError):
            # Fallback to older API
            from spl.token.instructions import create_initialize_mint
            init_mint_ix = create_initialize_mint(
                mint=mint_pubkey,
                decimals=decimals,
                mint_authority=self.wallet_pubkey,
                freeze_authority=self.wallet_pubkey,
                program_id=TOKEN_PROGRAM_ID
            )
        transaction.add(init_mint_ix)
        
        # Create associated token account if initial supply > 0
        if initial_supply > 0:
            ata = self.get_associated_token_address(mint_pubkey, self.wallet_pubkey)
            
            # Check if ATA exists
            ata_info = self.client.get_account_info(ata)
            if not ata_info.value:
                create_ata_ix = create_associated_token_account(
                    payer=self.wallet_pubkey,
                    owner=self.wallet_pubkey,
                    mint=mint_pubkey
                )
                transaction.add(create_ata_ix)
            
            # Mint initial supply
            try:
                mint_to_ix = create_mint_to_instruction(
                    mint=mint_pubkey,
                    dest=ata,
                    mint_authority=self.wallet_pubkey,
                    amount=initial_supply
                )
            except (NameError, AttributeError):
                from spl.token.instructions import create_mint_to
                mint_to_ix = create_mint_to(
                    mint=mint_pubkey,
                    dest=ata,
                    mint_authority=self.wallet_pubkey,
                    amount=initial_supply,
                    program_id=TOKEN_PROGRAM_ID
                )
            transaction.add(mint_to_ix)
        
        # Revoke mint authority if requested
        if revoke_mint_authority:
            try:
                revoke_ix = create_set_authority_instruction(
                    account=mint_pubkey,
                    current_authority=self.wallet_pubkey,
                    authority_type=AuthorityType.MintTokens,
                    new_authority=None
                )
            except (NameError, AttributeError):
                from spl.token.instructions import create_set_authority
                revoke_ix = create_set_authority(
                    account=mint_pubkey,
                    current_authority=self.wallet_pubkey,
                    authority_type=AuthorityType.MintTokens,
                    new_authority=None,
                    program_id=TOKEN_PROGRAM_ID
                )
            transaction.add(revoke_ix)
        
        # Metadata creation would require Metaplex Token Metadata program
        # This should be done separately after token creation
        metadata_pda = None
        if metadata_uri:
            logger.info(f"Metadata URI provided: {metadata_uri}")
            logger.info("Note: On-chain metadata creation requires Metaplex setup. Token created without on-chain metadata.")
        
        # Get recent blockhash
        recent_blockhash = self.client.get_latest_blockhash().value.blockhash
        
        # Sign transaction
        transaction.recent_blockhash = recent_blockhash
        transaction.sign(self.keypair, mint_keypair)
        
        # Send transaction
        signature = self.client.send_transaction(transaction, self.keypair, mint_keypair).value
        
        # Wait for confirmation
        try:
            self.client.confirm_transaction(signature, commitment=Confirmed)
        except Exception as e:
            logger.warning(f"Transaction confirmation error: {e}")
        
        result = {
            'mint_address': str(mint_pubkey),
            'transaction_signature': str(signature),
            'explorer_url': f"https://solscan.io/tx/{signature}",
            'metadata_pda': str(metadata_pda) if metadata_pda else None,
            'decimals': decimals,
            'initial_supply': initial_supply,
            'mint_authority_revoked': revoke_mint_authority
        }
        
        return result
    
    def get_balance(self, address: Optional[Pubkey] = None) -> int:
        """Get SOL balance"""
        if address is None:
            address = self.wallet_pubkey
        return self.client.get_balance(address).value
    
    def get_token_balance(self, mint_address: str, owner_address: Optional[str] = None) -> int:
        """Get token balance for an owner"""
        if owner_address is None:
            owner_address = str(self.wallet_pubkey)
        
        mint_pubkey = Pubkey.from_string(mint_address)
        owner_pubkey = Pubkey.from_string(owner_address)
        ata = self.get_associated_token_address(mint_pubkey, owner_pubkey)
        
        account_info = self.client.get_account_info(ata)
        if account_info.value:
            from spl.token.state import Account
            account_data = Account.from_bytes(account_info.value.data)
            return account_data.amount
        return 0
