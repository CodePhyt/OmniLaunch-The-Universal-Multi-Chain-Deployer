# 🚀 OmniLaunch CLI - The Universal Multi-Chain Token Deployer

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production--ready-brightgreen.svg)

**Deploy tokens across ALL major blockchain networks with a single, unified interface**

[Features](#-features) • [Installation](#-installation) • [Quick Start](#-quick-start) • [Architecture](#-architecture) • [Documentation](#-documentation)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Supported Networks](#-supported-networks)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Architecture](#-architecture)
- [Usage Guide](#-usage-guide)
- [Configuration](#-configuration)
- [Security](#-security)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**OmniLaunch CLI** is a production-ready, open-source Python CLI tool that enables developers to deploy ERC20 (EVM) and SPL (Solana) tokens across multiple blockchain networks using a single, unified command-line interface. Built with security and ease-of-use in mind, OmniLaunch eliminates the need to juggle multiple tools and wallets for different chains.

### Why OmniLaunch?

- ✅ **Unified Interface**: One tool for all chains - no need to learn different deployment processes
- ✅ **Production-Ready**: Battle-tested code with comprehensive error handling
- ✅ **Secure by Default**: Private key encryption, secure input handling, and best practices
- ✅ **Beautiful UI**: Rich terminal interface with progress indicators and color-coded messages
- ✅ **Auto-Verification**: Automatic contract verification on block explorers
- ✅ **Extensible**: Easy to add new networks and features

---

## ✨ Features

### EVM Chains Support
- 🟢 **Ethereum Mainnet & Testnets**
- 🟡 **Binance Smart Chain (BSC)**
- 🟣 **Polygon**
- 🔵 **Arbitrum One**
- 🟠 **Avalanche C-Chain**
- 🔷 **Base**
- 🟦 **Optimism**

### Token Features
- 💰 **Tax System**: Configurable transfer tax (up to 10%)
- 🔨 **Mintable Tokens**: Optional minting capability
- 🔥 **Burnable Tokens**: Optional burning functionality
- ✅ **Auto-Verification**: Automatic contract verification on Etherscan, BscScan, etc.
- 🔐 **Security Options**: Revoke mint authority (Solana), owner controls

### Developer Experience
- 🎨 **Interactive Wizard**: Step-by-step token configuration
- 📊 **Rich Terminal UI**: Beautiful tables, spinners, and progress indicators
- ⚡ **Gas Estimation**: Automatic EIP-1559 gas estimation (EVM)
- 📝 **Metadata Support**: IPFS metadata upload (via Pinata)
- 🔍 **Error Handling**: Comprehensive error messages and recovery suggestions

---

## 🌐 Supported Networks

### EVM-Compatible Chains
| Network | Chain ID | Explorer | Status |
|---------|----------|----------|--------|
| Ethereum | 1 | Etherscan | ✅ Supported |
| BSC | 56 | BscScan | ✅ Supported |
| Polygon | 137 | PolygonScan | ✅ Supported |
| Arbitrum | 42161 | Arbiscan | ✅ Supported |
| Avalanche | 43114 | Snowtrace | ✅ Supported |
| Base | 8453 | BaseScan | ✅ Supported |
| Optimism | 10 | Optimistic Etherscan | ✅ Supported |
| **Any EVM Chain** | Custom | Custom | ✅ Supported (via RPC URL) |

### Solana
| Network | RPC URL | Explorer | Status |
|---------|---------|----------|--------|
| Solana Mainnet | api.mainnet-beta.solana.com | Solscan | ✅ Supported |
| Solana Devnet | api.devnet.solana.com | Solscan | ✅ Supported |
| **Custom Solana** | Custom | Custom | ✅ Supported |

---

## 📦 Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Git (optional, for cloning)

### One-Command Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/omnilaunch-cli.git
cd omnilaunch-cli

# Install dependencies
pip install -r requirements.txt

# Validate setup (recommended)
python scripts/validate_setup.py

# Copy environment template (optional)
cp env.example .env
```

### Alternative: Direct pip Install (when published)

```bash
pip install omnilaunch-cli
```

---

## 🚀 Quick Start

### 1. Basic Usage

```bash
# Run the interactive wizard
python main.py

# Or specify a network directly
python main.py --network ethereum
```

### 2. Configuration

Create a `.env` file in the project root (or use `.env.example` as a template):

```env
# Private Keys (optional - you'll be prompted if not set)
EVM_PRIVATE_KEY=your_private_key_here
SOLANA_PRIVATE_KEY=your_solana_private_key_here

# RPC URLs (optional - defaults provided)
ETHEREUM_RPC_URL=https://eth.llamarpc.com
BSC_RPC_URL=https://bsc-dataseed.binance.org

# Explorer API Keys (for contract verification)
ETHERSCAN_API_KEY=your_api_key
BSCSCAN_API_KEY=your_api_key

# Pinata API Keys (for IPFS metadata upload - optional)
PINATA_API_KEY=your_pinata_key
PINATA_SECRET_KEY=your_pinata_secret
```

### 3. Deploy Your First Token

```bash
# Start the interactive wizard
python main.py

# Follow the prompts:
# 1. Select a network (Ethereum, BSC, Polygon, etc.)
# 2. Enter your private key (or use .env file)
# 3. Configure your token (name, symbol, supply, features)
# 4. Confirm deployment
# 5. Wait for confirmation
```

### 4. Example: Deploy on Ethereum

```bash
python main.py --network ethereum
```

**Example Output:**
```
╔═══════════════════════════════════════════════════════════╗
║         🚀 OmniLaunch CLI - Universal Token Deployer     ║
╚═══════════════════════════════════════════════════════════╝

Available Networks:
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ ID              ┃ Network                     ┃ Type        ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ ethereum        │ Ethereum Mainnet            │ EVM         │
│ bsc             │ Binance Smart Chain         │ EVM         │
│ polygon         │ Polygon                     │ EVM         │
└─────────────────┴─────────────────────────────┴─────────────┘

Select a network [ethereum]: ethereum
Token Name: My Awesome Token
Token Symbol: MAT
Initial Supply: 1000000
...
```

---

## 🏗️ Architecture

### System Architecture

```mermaid
graph TB
    A[CLI Interface - main.py] --> B[Network Selection]
    B --> C{EVM or Solana?}
    C -->|EVM| D[EVM Engine]
    C -->|Solana| E[Solana Engine]
    
    D --> F[Contract Compiler]
    D --> G[Gas Estimator]
    D --> H[Explorer API]
    
    E --> I[SPL Token Creator]
    E --> J[Metadata Handler]
    
    F --> K[Solidity Template]
    G --> L[EIP-1559 Support]
    H --> M[Etherscan/BscScan]
    
    I --> N[Mint Account]
    I --> O[Associated Token Account]
    J --> P[IPFS Uploader]
    
    style A fill:#4a90e2
    style D fill:#50c878
    style E fill:#9945ff
```

### Project Structure

```
omnilaunch-cli/
├── contracts/
│   └── ERC20Template.sol      # Solidity contract template
├── core/
│   ├── __init__.py
│   ├── evm_engine.py          # EVM deployment engine
│   └── solana_engine.py       # Solana deployment engine
├── utils/
│   ├── __init__.py
│   ├── gas_estimator.py       # Gas estimation utilities
│   ├── metadata_uploader.py   # IPFS metadata upload
│   └── api_connectors.py      # Explorer API connectors
├── main.py                    # CLI entry point
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
└── README.md                 # This file
```

### Component Overview

#### 1. **EVM Engine** (`core/evm_engine.py`)
- Handles all EVM-compatible chain deployments
- Compiles Solidity contracts using `py-solc-x`
- Manages gas estimation (EIP-1559)
- Integrates with explorer APIs for verification

#### 2. **Solana Engine** (`core/solana_engine.py`)
- Creates SPL tokens using `spl-token` library
- Manages mint accounts and associated token accounts
- Supports metadata creation (off-chain)
- Handles mint authority revocation

#### 3. **Gas Estimator** (`utils/gas_estimator.py`)
- Implements EIP-1559 gas estimation for EVM
- Calculates priority fees for Solana
- Provides transaction parameter builders

#### 4. **Metadata Uploader** (`utils/metadata_uploader.py`)
- Creates standard token metadata JSON
- Uploads to IPFS via Pinata API
- Supports custom metadata formats

#### 5. **API Connectors** (`utils/api_connectors.py`)
- Etherscan API integration
- BscScan API integration
- Contract verification automation

---

## 📖 Usage Guide

### Command-Line Options

```bash
python main.py [OPTIONS]

Options:
  -n, --network TEXT    Network to deploy on (ethereum, bsc, polygon, etc.)
  -r, --rpc-url TEXT    Custom RPC URL
  -k, --private-key     Private key (not recommended, use .env file)
  --skip-wizard         Skip interactive wizard
  --help                Show this message and exit
```

### Network Selection

OmniLaunch supports predefined networks and custom RPC URLs:

```bash
# Predefined networks
python main.py --network ethereum
python main.py --network bsc
python main.py --network polygon
python main.py --network solana

# Custom RPC URL
python main.py --rpc-url https://your-custom-rpc.com
```

### Token Configuration

#### EVM Token Features

When deploying on EVM chains, you can configure:

- **Tax System**: Set a transfer tax (0-10%)
  - Tax rate in basis points (100 = 1%)
  - Tax recipient address
  - Tax exclusions (whitelist addresses)

- **Minting**: Enable/disable token minting
  - Owner can mint additional tokens
  - Can be disabled permanently

- **Burning**: Enable/disable token burning
  - Users can burn their tokens
  - Owner can burn tokens

- **Verification**: Auto-verify on explorer
  - Requires API key
  - Supports Etherscan, BscScan, PolygonScan, etc.

#### Solana Token Features

When deploying on Solana:

- **Decimals**: Configure token decimals (default: 9)
- **Initial Supply**: Mint initial supply to your wallet
- **Mint Authority**: Option to revoke after deployment (security)
- **Metadata**: Add IPFS/Arweave metadata URI

### Example Deployments

#### Example 1: Basic ERC20 on Ethereum

```bash
python main.py --network ethereum

# Follow prompts:
# - Token Name: "My Token"
# - Symbol: "MTK"
# - Initial Supply: 1000000
# - Tax: Disabled
# - Minting: Disabled
# - Burning: Enabled
# - Verify: Yes
```

#### Example 2: Tax Token on BSC

```bash
python main.py --network bsc

# Follow prompts:
# - Token Name: "Tax Token"
# - Symbol: "TAX"
# - Initial Supply: 10000000
# - Tax Rate: 500 (5%)
# - Tax Recipient: <your_address>
# - Minting: Enabled
# - Burning: Enabled
```

#### Example 3: Solana Token with Metadata

```bash
python main.py --network solana

# Follow prompts:
# - Token Name: "Solana Token"
# - Symbol: "SOLT"
# - Decimals: 9
# - Initial Supply: 1000000
# - Revoke Mint Authority: Yes
# - Metadata URI: ipfs://QmYourHash
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `EVM_PRIVATE_KEY` | EVM private key | No* | Prompt |
| `SOLANA_PRIVATE_KEY` | Solana private key (base58) | No* | Prompt |
| `ETHEREUM_RPC_URL` | Ethereum RPC URL | No | Public RPC |
| `BSC_RPC_URL` | BSC RPC URL | No | Public RPC |
| `ETHERSCAN_API_KEY` | Etherscan API key | No | N/A |
| `BSCSCAN_API_KEY` | BscScan API key | No | N/A |
| `PINATA_API_KEY` | Pinata API key | No | N/A |
| `PINATA_SECRET_KEY` | Pinata secret key | No | N/A |

*Required for deployment, but will be prompted if not set.

### RPC Provider Recommendations

For production use, we recommend using dedicated RPC providers:

- **Ethereum**: Alchemy, Infura, QuickNode
- **BSC**: BSC RPC endpoints, QuickNode
- **Polygon**: Alchemy, QuickNode, Infura
- **Solana**: Helius, QuickNode, Alchemy

Update your `.env` file:

```env
ETHEREUM_RPC_URL=https://eth-mainnet.g.alchemy.com/v2/YOUR_API_KEY
BSC_RPC_URL=https://bsc-dataseed.binance.org
POLYGON_RPC_URL=https://polygon-mainnet.g.alchemy.com/v2/YOUR_API_KEY
SOLANA_RPC_URL=https://mainnet.helius-rpc.com/?api-key=YOUR_API_KEY
```

---

## 🔒 Security

### Best Practices

1. **Private Key Management**
   - ⚠️ **Never commit private keys to version control**
   - ✅ Use `.env` file (add to `.gitignore`)
   - ✅ Use hardware wallets when possible
   - ✅ Consider using key management services for production

2. **Environment Variables**
   ```bash
   # Add .env to .gitignore
   echo ".env" >> .gitignore
   ```

3. **Network Security**
   - Use HTTPS RPC endpoints
   - Verify RPC endpoint authenticity
   - Consider rate limiting for public RPCs

4. **Contract Security**
   - Review contract code before deployment
   - Use audited contract templates (OpenZeppelin)
   - Test on testnets first

5. **Token Security (Solana)**
   - Always revoke mint authority after deployment
   - Store mint keypair securely
   - Verify token parameters before deployment

### Security Features

- ✅ Secure private key input (hidden from terminal)
- ✅ No private key logging
- ✅ Environment variable encryption support
- ✅ Transaction simulation before sending
- ✅ Balance checks before deployment

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make your changes**
4. **Test thoroughly**
5. **Submit a pull request**

### Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/omnilaunch-cli.git
cd omnilaunch-cli

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt

# Validate setup
python scripts/validate_setup.py

# Test network connections
python scripts/test_network_connection.py

# Run tests
python -m pytest tests/ -v
```

### Utility Scripts

OmniLaunch CLI includes helpful utility scripts:

```bash
# Validate your setup
python scripts/validate_setup.py

# Test network connectivity
python scripts/test_network_connection.py
```

### Code Style

- Follow PEP 8 guidelines
- Use type hints
- Document all functions
- Write unit tests for new features

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [OpenZeppelin](https://openzeppelin.com/) for the audited contract templates
- [Web3.py](https://web3py.readthedocs.io/) for EVM blockchain interaction
- [Solana Python SDK](https://solana.readthedocs.io/) for Solana integration
- [Rich](https://github.com/Textualize/rich) for the beautiful terminal UI

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/omnilaunch-cli/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/omnilaunch-cli/discussions)
- **Documentation**: [Full Documentation](https://omnilaunch.readthedocs.io)

---

<div align="center">

**Built with ❤️ for the Web3 community**

⭐ Star this repo if you find it useful!

</div>
