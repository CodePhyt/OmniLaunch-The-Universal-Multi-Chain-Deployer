# Changelog

All notable changes to OmniLaunch CLI will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-16

### Added
- Initial release of OmniLaunch CLI
- Support for EVM chains: Ethereum, BSC, Polygon, Arbitrum, Avalanche, Base, Optimism
- Support for Solana mainnet and devnet
- Interactive token deployment wizard with Rich UI
- ERC20 token deployment with configurable features:
  - Tax system (0-10%)
  - Mintable tokens
  - Burnable tokens
- SPL token deployment on Solana with:
  - Configurable decimals
  - Mint authority revocation
  - Metadata support
- Automatic contract verification on block explorers
- Gas estimation with EIP-1559 support
- IPFS metadata upload via Pinata
- Secure private key handling
- Comprehensive error handling
- Beautiful terminal UI with tables, spinners, and progress indicators
- Support for custom RPC URLs
- Environment variable configuration
- Comprehensive documentation and README

### Security
- Secure private key input (hidden from terminal)
- No private key logging
- Balance checks before deployment
- Transaction validation

### Documentation
- Complete README with architecture diagrams
- Quick start guide
- Contributing guidelines
- License file

[1.0.0]: https://github.com/yourusername/omnilaunch-cli/releases/tag/v1.0.0
