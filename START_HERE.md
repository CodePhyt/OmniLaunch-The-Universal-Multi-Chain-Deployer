# 🚀 START HERE - OmniLaunch CLI

Welcome to **OmniLaunch CLI** - The Universal Multi-Chain Token Deployment Tool!

## ⚡ Quick Setup (3 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Validate Setup
```bash
python scripts/validate_setup.py
```

### 3. Run the CLI
```bash
python main.py
```

That's it! You're ready to deploy tokens across all major blockchain networks! 🎉

---

## 📖 Documentation Guide

**New to the project?** Start here:

1. **[README.md](README.md)** - Complete documentation with all features, examples, and guides
2. **[QUICKSTART.md](QUICKSTART.md)** - Quick reference for common tasks
3. **[DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)** - Before deploying, check this!

**Want to contribute?**
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Understanding the codebase

**Need examples?**
- **[examples/example_deployment.py](examples/example_deployment.py)** - Programmatic usage

---

## 🎯 What Can You Do?

### Deploy Tokens On:
- ✅ **Ethereum** - Mainnet & Testnets
- ✅ **Binance Smart Chain (BSC)**
- ✅ **Polygon**
- ✅ **Arbitrum**
- ✅ **Avalanche**
- ✅ **Base**
- ✅ **Optimism**
- ✅ **Solana** - Mainnet & Devnet
- ✅ **Any EVM Chain** - Via custom RPC

### Token Features:
- 💰 **Tax System** - Configurable transfer tax (0-10%)
- 🔨 **Minting** - Optional mintable tokens
- 🔥 **Burning** - Optional burnable tokens
- ✅ **Auto-Verification** - Automatic explorer verification
- 📝 **Metadata** - IPFS metadata support

---

## 🛠️ Utility Commands

```bash
# Validate your setup
python scripts/validate_setup.py

# Test network connectivity
python scripts/test_network_connection.py

# Run tests
python -m pytest tests/ -v

# See all options
python main.py --help
```

---

## 🔐 Security First!

⚠️ **IMPORTANT**: 
- Never commit your `.env` file or private keys
- Always test on testnet first
- Use dedicated RPC endpoints for production
- Keep your private keys secure

---

## 📞 Need Help?

1. Check the [README.md](README.md) for detailed documentation
2. Review [QUICKSTART.md](QUICKSTART.md) for common tasks
3. See [examples/](examples/) for code examples
4. Check [DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md) before mainnet

---

## 🎉 You're All Set!

Start deploying tokens with:
```bash
python main.py
```

Happy deploying! 🚀

---

*OmniLaunch CLI v1.0.0 - Built for the Web3 Community*
