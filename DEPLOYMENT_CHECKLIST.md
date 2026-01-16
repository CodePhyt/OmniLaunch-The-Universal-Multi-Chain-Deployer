# Deployment Checklist

Use this checklist before deploying tokens on mainnet.

## Pre-Deployment

### 1. Environment Setup
- [ ] Python 3.9+ installed
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Setup validated (`python scripts/validate_setup.py`)
- [ ] Network connections tested (`python scripts/test_network_connection.py`)

### 2. Configuration
- [ ] `.env` file created (copy from `env.example`)
- [ ] Private key securely stored (never commit to git)
- [ ] RPC URLs configured (use dedicated endpoints for production)
- [ ] Explorer API keys added (for contract verification)

### 3. Wallet Security
- [ ] Private key backed up securely
- [ ] Wallet has sufficient native tokens for gas
- [ ] Tested with small amounts on testnet first
- [ ] Hardware wallet considered for large deployments

## Testnet Testing

### 4. Test Deployment
- [ ] Deployed on testnet (Sepolia, BSC Testnet, etc.)
- [ ] Verified contract functionality
- [ ] Tested all token features (transfer, mint, burn, tax)
- [ ] Contract verified on testnet explorer
- [ ] Confirmed all parameters are correct

### 5. Gas Estimation
- [ ] Checked gas costs on testnet
- [ ] Verified sufficient balance for mainnet deployment
- [ ] Considered gas optimization if needed

## Mainnet Deployment

### 6. Final Checks
- [ ] Double-checked all token parameters
- [ ] Verified network selection (mainnet, not testnet!)
- [ ] Confirmed wallet balance (should have 3-5x estimated gas)
- [ ] Network connection stable

### 7. Deployment
- [ ] Started deployment during low gas periods (optional)
- [ ] Saved deployment transaction hash
- [ ] Saved contract/mint address
- [ ] Verified deployment success on explorer

### 8. Post-Deployment
- [ ] Contract verified on explorer (if API key configured)
- [ ] Tested token transfer (small amount)
- [ ] Verified token parameters on explorer
- [ ] Backed up deployment information
- [ ] Documented contract address and transaction hash

## Token-Specific Checks

### EVM Tokens
- [ ] Tax rate set correctly (if enabled)
- [ ] Tax recipient address verified
- [ ] Minting/burning enabled/disabled as intended
- [ ] Owner address is correct
- [ ] Contract verified on explorer

### Solana Tokens
- [ ] Mint authority revoked (if intended)
- [ ] Decimals set correctly
- [ ] Initial supply minted correctly
- [ ] Metadata URI correct (if provided)
- [ ] Mint address saved securely

## Security Checklist

- [ ] Private keys not in version control
- [ ] `.env` file in `.gitignore`
- [ ] No hardcoded secrets in code
- [ ] Contract code reviewed (if custom)
- [ ] Token parameters reviewed
- [ ] Security best practices followed

## Documentation

- [ ] Deployment details documented
- [ ] Contract addresses saved
- [ ] Transaction hashes saved
- [ ] Token parameters documented
- [ ] Network and date recorded

## Emergency Procedures

### If Deployment Fails
1. Check transaction on explorer
2. Verify gas limit was sufficient
3. Check network connectivity
4. Review error messages
5. Retry if safe (check for duplicate deployment)

### If Parameters Wrong
- If deployed with wrong parameters, you may need to:
  - Redeploy (if not yet distributed)
  - Create new token (if distributed)
  - Document the issue
  - Update community/users if needed

## Post-Deployment Monitoring

- [ ] Monitor first few transactions
- [ ] Verify token shows correctly in wallets
- [ ] Check DEX listings (if applicable)
- [ ] Monitor for any issues
- [ ] Keep deployment records for reference

---

**Remember**: Always test on testnet first! Mainnet deployments are permanent.
