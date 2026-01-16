# Scripts

Utility scripts for OmniLaunch CLI.

## Available Scripts

### validate_setup.py

Validates that your setup is correct before running the CLI.

```bash
python scripts/validate_setup.py
```

Checks:
- Python version (3.9+)
- Required dependencies
- Project structure
- Environment file (optional)

### test_network_connection.py

Tests connectivity to various blockchain networks.

```bash
python scripts/test_network_connection.py
```

Tests connections to:
- Ethereum
- BSC
- Polygon
- Solana

Useful for debugging connection issues.
