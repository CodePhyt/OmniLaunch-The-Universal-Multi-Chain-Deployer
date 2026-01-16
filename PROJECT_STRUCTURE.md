# Project Structure

This document provides an overview of the OmniLaunch CLI project structure.

```
OmniLaunch The Universal Multi-Chain Deployer/
│
├── contracts/                          # Solidity contract templates
│   ├── ERC20Template.sol              # OpenZeppelin-based template
│   └── ERC20Standalone.sol            # Standalone template (no dependencies)
│
├── core/                               # Core deployment engines
│   ├── __init__.py
│   ├── evm_engine.py                  # EVM chain deployment engine
│   └── solana_engine.py               # Solana deployment engine
│
├── utils/                              # Utility modules
│   ├── __init__.py
│   ├── gas_estimator.py               # Gas estimation (EIP-1559, Solana)
│   ├── metadata_uploader.py           # IPFS metadata upload (Pinata)
│   └── api_connectors.py              # Explorer API connectors
│
├── examples/                           # Example scripts
│   ├── README.md
│   └── example_deployment.py          # Programmatic usage examples
│
├── main.py                            # CLI entry point
├── setup.py                           # Package setup configuration
├── requirements.txt                   # Python dependencies
│
├── Documentation/
│   ├── README.md                      # Main documentation
│   ├── QUICKSTART.md                  # Quick start guide
│   ├── CONTRIBUTING.md                # Contribution guidelines
│   ├── CHANGELOG.md                   # Version history
│   └── PROJECT_STRUCTURE.md           # This file
│
├── Configuration/
│   ├── env.example                    # Environment variables template
│   ├── .gitignore                     # Git ignore rules
│   └── LICENSE                        # MIT License
│
└── roadmap.txt                        # Original project roadmap
```

## Key Components

### 1. Contracts (`/contracts`)
- **ERC20Template.sol**: Uses OpenZeppelin contracts (requires npm/node)
- **ERC20Standalone.sol**: Self-contained ERC20 implementation (no external deps)

### 2. Core Engines (`/core`)
- **evm_engine.py**: Handles all EVM-compatible chains
  - Contract compilation
  - Deployment
  - Verification
  - Gas estimation
  
- **solana_engine.py**: Handles Solana SPL tokens
  - Mint account creation
  - Associated token accounts
  - Metadata support
  - Authority management

### 3. Utilities (`/utils`)
- **gas_estimator.py**: Smart gas/priority fee calculation
- **metadata_uploader.py**: IPFS upload via Pinata
- **api_connectors.py**: Blockchain explorer integrations

### 4. CLI (`main.py`)
- Interactive wizard interface
- Rich terminal UI
- Network selection
- Token configuration
- Deployment orchestration

## File Purposes

| File | Purpose |
|------|---------|
| `main.py` | CLI entry point with interactive wizard |
| `setup.py` | Package installation configuration |
| `requirements.txt` | Python package dependencies |
| `README.md` | Comprehensive documentation |
| `QUICKSTART.md` | Quick start reference |
| `CONTRIBUTING.md` | Contribution guidelines |
| `CHANGELOG.md` | Version history |
| `env.example` | Environment variables template |
| `.gitignore` | Git ignore patterns |
| `LICENSE` | MIT License |

## Entry Points

### CLI Usage
```bash
python main.py                    # Interactive wizard
python main.py --network ethereum # Direct deployment
```

### Programmatic Usage
```python
from core.evm_engine import EVMEngine
from core.solana_engine import SolanaEngine

# See examples/example_deployment.py
```

## Dependencies

### Required
- Python 3.9+
- web3.py (EVM chains)
- solana/solders (Solana)
- rich (UI)
- click (CLI)

### Optional
- Pinata API keys (for IPFS upload)
- Explorer API keys (for verification)

## Extension Points

To add new features:

1. **New Network**: Add to `NETWORK_PRESETS` in `main.py`
2. **New Feature**: Extend engine classes in `/core`
3. **New Utility**: Add module to `/utils`
4. **New Contract**: Add to `/contracts` and update engine

## Testing

Test on testnets first:
- Ethereum: Sepolia, Goerli
- BSC: BSC Testnet
- Polygon: Mumbai
- Solana: Devnet

## Deployment

For production deployment:
1. Use dedicated RPC endpoints
2. Set API keys in `.env`
3. Test thoroughly on testnets
4. Monitor gas prices
5. Verify contracts after deployment
