# Quick Start Guide

## Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up environment (optional)
cp env.example .env
# Edit .env with your keys and API keys
```

## Basic Usage

### Interactive Wizard (Recommended)

```bash
python main.py
```

Follow the prompts to:
1. Select a network
2. Enter private key (or use .env)
3. Configure your token
4. Deploy!

### Quick Deploy Examples

```bash
# Deploy on Ethereum
python main.py --network ethereum

# Deploy on BSC
python main.py --network bsc

# Deploy on Solana
python main.py --network solana

# Use custom RPC
python main.py --rpc-url https://your-rpc-url.com
```

## Configuration

### Minimum Setup

1. **Private Key** - Set in `.env` or enter when prompted:
   ```env
   EVM_PRIVATE_KEY=your_private_key_here
   ```

2. **RPC URL** - Default public RPCs are used, but you can set custom ones:
   ```env
   ETHEREUM_RPC_URL=https://eth-mainnet.g.alchemy.com/v2/YOUR_KEY
   ```

### Optional Setup

3. **Explorer API Keys** - For contract verification:
   ```env
   ETHERSCAN_API_KEY=your_key_here
   BSCSCAN_API_KEY=your_key_here
   ```

4. **Pinata API** - For IPFS metadata upload:
   ```env
   PINATA_API_KEY=your_key_here
   PINATA_SECRET_KEY=your_secret_here
   ```

## Token Deployment Flow

### EVM Tokens (Ethereum, BSC, Polygon, etc.)

1. **Select Network**
2. **Configure Token:**
   - Name and Symbol
   - Initial Supply
   - Tax Rate (0-10%)
   - Minting (Enable/Disable)
   - Burning (Enable/Disable)
3. **Deploy & Verify** (if API key provided)

### Solana Tokens

1. **Select Solana Network**
2. **Configure Token:**
   - Name and Symbol
   - Decimals (default: 9)
   - Initial Supply
   - Revoke Mint Authority (Recommended: Yes)
   - Metadata URI (Optional)
3. **Deploy**

## Common Issues

### Insufficient Funds

Make sure you have enough native tokens:
- **Ethereum**: ~0.01 ETH for deployment
- **BSC**: ~0.01 BNB
- **Polygon**: ~0.1 MATIC
- **Solana**: ~0.01 SOL

### RPC Connection Errors

- Check your internet connection
- Try a different RPC endpoint
- Verify RPC URL is correct

### Compilation Errors

- Ensure you have internet (for downloading compiler)
- Check Solidity version compatibility
- Verify contract template exists

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [Architecture](#architecture) for technical details
- Report issues on GitHub

Happy deploying! 🚀
