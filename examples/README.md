# Examples

This directory contains example scripts demonstrating how to use OmniLaunch CLI programmatically.

## Files

- `example_deployment.py` - Shows how to deploy tokens programmatically (EVM and Solana)

## Usage

```bash
# Make sure you have your .env file configured
python examples/example_deployment.py
```

## Important Notes

⚠️ **These examples will deploy real tokens on real networks!**

- Make sure you're using testnet RPC URLs for testing
- Ensure you have sufficient native tokens for gas fees
- Never commit your private keys to version control

## Customization

You can modify these examples to:
- Integrate with your own applications
- Automate token deployments
- Build deployment pipelines
- Add custom validation logic
