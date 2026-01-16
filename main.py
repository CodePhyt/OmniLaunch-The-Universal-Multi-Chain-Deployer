#!/usr/bin/env python3
"""
OmniLaunch CLI - The Universal Multi-Chain Token Deployment Tool
Main entry point for the CLI application
"""

import os
import sys
import getpass
import logging
from typing import Optional, Dict, Any
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.spinner import Spinner
from rich.text import Text
from rich.progress import Progress, SpinnerColumn, TextColumn
import click
from dotenv import load_dotenv

from core.evm_engine import EVMEngine
from core.solana_engine import SolanaEngine
from utils.metadata_uploader import MetadataUploader

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

console = Console()

# Network presets
NETWORK_PRESETS = {
    "ethereum": {
        "name": "Ethereum Mainnet",
        "rpc_url": os.getenv("ETHEREUM_RPC_URL", "https://eth.llamarpc.com"),
        "explorer_api_key": "ETHERSCAN_API_KEY"
    },
    "bsc": {
        "name": "Binance Smart Chain",
        "rpc_url": os.getenv("BSC_RPC_URL", "https://bsc-dataseed.binance.org"),
        "explorer_api_key": "BSCSCAN_API_KEY"
    },
    "polygon": {
        "name": "Polygon",
        "rpc_url": os.getenv("POLYGON_RPC_URL", "https://polygon-rpc.com"),
        "explorer_api_key": "POLYGONSCAN_API_KEY"
    },
    "arbitrum": {
        "name": "Arbitrum One",
        "rpc_url": os.getenv("ARBITRUM_RPC_URL", "https://arb1.arbitrum.io/rpc"),
        "explorer_api_key": "ARBISCAN_API_KEY"
    },
    "avalanche": {
        "name": "Avalanche C-Chain",
        "rpc_url": os.getenv("AVALANCHE_RPC_URL", "https://api.avax.network/ext/bc/C/rpc"),
        "explorer_api_key": "SNOWTRACE_API_KEY"
    },
    "base": {
        "name": "Base",
        "rpc_url": os.getenv("BASE_RPC_URL", "https://mainnet.base.org"),
        "explorer_api_key": "BASESCAN_API_KEY"
    },
    "optimism": {
        "name": "Optimism",
        "rpc_url": os.getenv("OPTIMISM_RPC_URL", "https://mainnet.optimism.io"),
        "explorer_api_key": "OPTIMISTIC_ETHERSCAN_API_KEY"
    },
    "solana": {
        "name": "Solana Mainnet",
        "rpc_url": os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com"),
        "explorer_api_key": None
    }
}


def print_banner():
    """Print the OmniLaunch banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║         🚀 OmniLaunch CLI - Universal Token Deployer     ║
    ║                                                           ║
    ║     Deploy tokens across ALL major blockchain networks    ║
    ║              with a single, unified interface             ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")


def select_network() -> Dict[str, Any]:
    """Interactive network selection"""
    table = Table(title="Available Networks", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=12)
    table.add_column("Network", style="green")
    table.add_column("Type", style="yellow")
    
    evm_networks = []
    solana_networks = []
    
    for key, value in NETWORK_PRESETS.items():
        if key == "solana":
            table.add_row(key, value["name"], "Solana")
            solana_networks.append(key)
        else:
            table.add_row(key, value["name"], "EVM")
            evm_networks.append(key)
    
    console.print(table)
    console.print()
    
    network = Prompt.ask(
        "Select a network",
        choices=list(NETWORK_PRESETS.keys()) + ["custom"],
        default="ethereum"
    ).lower()
    
    if network == "custom":
        network_type = Prompt.ask("Network type", choices=["evm", "solana"], default="evm")
        rpc_url = Prompt.ask("Enter RPC URL")
        return {
            "name": "Custom Network",
            "rpc_url": rpc_url,
            "type": network_type,
            "explorer_api_key": None
        }
    
    preset = NETWORK_PRESETS[network]
    network_type = "solana" if network == "solana" else "evm"
    
    return {
        "name": preset["name"],
        "rpc_url": preset["rpc_url"],
        "type": network_type,
        "explorer_api_key": preset["explorer_api_key"],
        "network_key": network
    }


def get_private_key(env_var: Optional[str] = None) -> str:
    """Get private key from environment or secure input"""
    if env_var and os.getenv(env_var):
        return os.getenv(env_var)
    
    console.print("\n[bold yellow]Private Key Security[/bold yellow]")
    console.print("Enter your private key (it will be hidden)")
    private_key = getpass.getpass("Private Key: ")
    
    if not private_key:
        console.print("[bold red]Error: Private key is required![/bold red]")
        sys.exit(1)
    
    return private_key


def token_wizard_evm(engine: EVMEngine, explorer_api_key: Optional[str] = None) -> Dict[str, Any]:
    """Interactive token creation wizard for EVM chains"""
    console.print("\n[bold cyan]Token Configuration Wizard[/bold cyan]\n")
    
    # Basic token info
    name = Prompt.ask("Token Name", default="My Token")
    symbol = Prompt.ask("Token Symbol", default="MTK").upper()
    initial_supply = int(Prompt.ask("Initial Supply", default="1000000"))
    
    # Advanced features
    console.print("\n[bold yellow]Advanced Features[/bold yellow]")
    has_tax = Confirm.ask("Enable tax on transfers?", default=False)
    tax_rate = 0
    tax_recipient = None
    
    if has_tax:
        tax_rate_basis = int(Prompt.ask("Tax Rate (basis points, 100 = 1%)", default="0"))
        if tax_rate_basis > 0:
            tax_rate = tax_rate_basis
            tax_recipient = Prompt.ask("Tax Recipient Address", default=engine.from_address)
    
    minting_enabled = Confirm.ask("Enable minting?", default=False)
    burning_enabled = Confirm.ask("Enable burning?", default=False)
    
    # Verification
    verify_contract = Confirm.ask("Verify contract on explorer?", default=True)
    
    # Summary
    summary_table = Table(title="Deployment Summary", show_header=True)
    summary_table.add_column("Parameter", style="cyan")
    summary_table.add_column("Value", style="green")
    
    summary_table.add_row("Token Name", name)
    summary_table.add_row("Token Symbol", symbol)
    summary_table.add_row("Initial Supply", f"{initial_supply:,}")
    summary_table.add_row("Tax Rate", f"{tax_rate / 100}%" if tax_rate > 0 else "Disabled")
    summary_table.add_row("Minting", "Enabled" if minting_enabled else "Disabled")
    summary_table.add_row("Burning", "Enabled" if burning_enabled else "Disabled")
    summary_table.add_row("Verification", "Yes" if verify_contract else "No")
    
    console.print("\n")
    console.print(summary_table)
    
    if not Confirm.ask("\nProceed with deployment?", default=True):
        console.print("[yellow]Deployment cancelled.[/yellow]")
        sys.exit(0)
    
    # Check balance
    balance = engine.get_balance()
    console.print(f"\n[cyan]Wallet Balance:[/cyan] {engine.web3.from_wei(balance, 'ether'):.6f} ETH/BNB")
    
    if balance < engine.web3.to_wei(0.001, 'ether'):
        console.print("[bold red]Warning: Low balance! You may not have enough funds for deployment.[/bold red]")
        if not Confirm.ask("Continue anyway?", default=False):
            sys.exit(0)
    
    # Deploy
    with console.status("[bold green]Deploying token..."):
        try:
            result = engine.deploy_token(
                name=name,
                symbol=symbol,
                initial_supply=initial_supply,
                tax_rate=tax_rate,
                tax_recipient=tax_recipient,
                minting_enabled=minting_enabled,
                burning_enabled=burning_enabled,
                verify=verify_contract,
                explorer_api_key=explorer_api_key
            )
            return result
        except Exception as e:
            console.print(f"[bold red]Deployment failed:[/bold red] {str(e)}")
            logger.exception("Deployment error")
            sys.exit(1)


def token_wizard_solana(engine: SolanaEngine) -> Dict[str, Any]:
    """Interactive token creation wizard for Solana"""
    console.print("\n[bold cyan]Token Configuration Wizard (Solana)[/bold cyan]\n")
    
    # Basic token info
    name = Prompt.ask("Token Name", default="My Token")
    symbol = Prompt.ask("Token Symbol", default="MTK").upper()
    decimals = int(Prompt.ask("Decimals", default="9"))
    initial_supply = int(Prompt.ask("Initial Supply", default="1000000"))
    
    # Security
    revoke_mint_authority = Confirm.ask("Revoke mint authority after deployment? (Recommended for security)", default=True)
    
    # Metadata
    use_metadata = Confirm.ask("Add metadata URI?", default=False)
    metadata_uri = None
    if use_metadata:
        metadata_uri = Prompt.ask("Metadata URI (IPFS, Arweave, etc.)")
    
    # Summary
    summary_table = Table(title="Deployment Summary", show_header=True)
    summary_table.add_column("Parameter", style="cyan")
    summary_table.add_column("Value", style="green")
    
    summary_table.add_row("Token Name", name)
    summary_table.add_row("Token Symbol", symbol)
    summary_table.add_row("Decimals", str(decimals))
    summary_table.add_row("Initial Supply", f"{initial_supply:,}")
    summary_table.add_row("Revoke Mint Authority", "Yes" if revoke_mint_authority else "No")
    summary_table.add_row("Metadata URI", metadata_uri or "None")
    
    console.print("\n")
    console.print(summary_table)
    
    if not Confirm.ask("\nProceed with deployment?", default=True):
        console.print("[yellow]Deployment cancelled.[/yellow]")
        sys.exit(0)
    
    # Check balance
    balance = engine.get_balance()
    balance_sol = balance / 1e9
    console.print(f"\n[cyan]Wallet Balance:[/cyan] {balance_sol:.6f} SOL")
    
    if balance < 0.01 * 1e9:  # Less than 0.01 SOL
        console.print("[bold red]Warning: Low balance! You may not have enough funds for deployment.[/bold red]")
        if not Confirm.ask("Continue anyway?", default=False):
            sys.exit(0)
    
    # Deploy
    with console.status("[bold green]Deploying token..."):
        try:
            result = engine.deploy_token(
                name=name,
                symbol=symbol,
                decimals=decimals,
                initial_supply=initial_supply,
                metadata_uri=metadata_uri,
                revoke_mint_authority=revoke_mint_authority
            )
            return result
        except Exception as e:
            console.print(f"[bold red]Deployment failed:[/bold red] {str(e)}")
            logger.exception("Deployment error")
            sys.exit(1)


def display_result(result: Dict[str, Any], network_type: str):
    """Display deployment results"""
    console.print("\n[bold green]✓ Deployment Successful![/bold green]\n")
    
    result_table = Table(title="Deployment Details", show_header=True)
    result_table.add_column("Field", style="cyan")
    result_table.add_column("Value", style="green")
    
    if network_type == "evm":
        result_table.add_row("Contract Address", result.get('contract_address', 'N/A'))
        result_table.add_row("Transaction Hash", result.get('transaction_hash', 'N/A'))
        result_table.add_row("Chain", result.get('chain_name', 'N/A'))
        
        explorer = result.get('explorer_url', {})
        if explorer.get('contract'):
            result_table.add_row("Contract Explorer", explorer['contract'])
        if explorer.get('transaction'):
            result_table.add_row("Transaction Explorer", explorer['transaction'])
        
        if 'verified' in result:
            verified_status = "✓ Verified" if result['verified'] else "✗ Not Verified"
            result_table.add_row("Verification", verified_status)
    else:
        result_table.add_row("Mint Address", result.get('mint_address', 'N/A'))
        result_table.add_row("Transaction Signature", result.get('transaction_signature', 'N/A'))
        result_table.add_row("Explorer", result.get('explorer_url', 'N/A'))
        result_table.add_row("Decimals", str(result.get('decimals', 'N/A')))
        result_table.add_row("Mint Authority Revoked", "Yes" if result.get('mint_authority_revoked') else "No")
    
    console.print(result_table)
    console.print("\n[bold cyan]🎉 Your token has been deployed successfully![/bold cyan]\n")


@click.command()
@click.option('--network', '-n', help='Network to deploy on')
@click.option('--rpc-url', '-r', help='Custom RPC URL')
@click.option('--private-key', '-k', help='Private key (not recommended, use .env file)')
@click.option('--skip-wizard', is_flag=True, help='Skip interactive wizard (requires additional params)')
def main(network: Optional[str], rpc_url: Optional[str], private_key: Optional[str], skip_wizard: bool):
    """OmniLaunch CLI - Deploy tokens across all major blockchain networks"""
    
    print_banner()
    
    try:
        # Select network
        if network and network.lower() in NETWORK_PRESETS:
            network_info = NETWORK_PRESETS[network.lower()]
            network_type = "solana" if network.lower() == "solana" else "evm"
            network_config = {
                "name": network_info["name"],
                "rpc_url": rpc_url or network_info["rpc_url"],
                "type": network_type,
                "explorer_api_key": network_info["explorer_api_key"],
                "network_key": network.lower()
            }
        elif rpc_url:
            network_config = {
                "name": "Custom Network",
                "rpc_url": rpc_url,
                "type": "evm",  # Default to EVM for custom RPC
                "explorer_api_key": None
            }
        else:
            network_config = select_network()
        
        network_type = network_config["type"]
        
        # Get private key
        if private_key:
            key = private_key
        else:
            key = get_private_key()
        
        # Initialize engine
        console.print(f"\n[cyan]Connecting to {network_config['name']}...[/cyan]")
        
        if network_type == "solana":
            engine = SolanaEngine(network_config["rpc_url"], key)
            result = token_wizard_solana(engine) if not skip_wizard else {}
        else:
            engine = EVMEngine(network_config["rpc_url"], key)
            
            # Get explorer API key if needed
            explorer_api_key = None
            if network_config.get("explorer_api_key"):
                explorer_api_key = os.getenv(network_config["explorer_api_key"])
            
            result = token_wizard_evm(engine, explorer_api_key) if not skip_wizard else {}
        
        # Display results
        if result:
            display_result(result, network_type)
        
    except KeyboardInterrupt:
        console.print("\n[yellow]Operation cancelled by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")
        logger.exception("Fatal error")
        sys.exit(1)


if __name__ == "__main__":
    main()
