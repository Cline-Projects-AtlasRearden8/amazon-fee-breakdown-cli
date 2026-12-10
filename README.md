# Amazon Fee Breakdown CLI

Offline-first Python CLI for Amazon resellers who check fees one item at a time on the web.

Computes referral, FBA, and closure fees per SKU, minimum profitable price, and exports CSV/JSON tables.

## Usage

Copy-paste commands:

```bash
# Compute fees for a single SKU (name, price, cost, category, size_tier):
python3 amazon_fee_breakdown.py "Widget,9.99,7.5,electronics,small-standard"

# Output JSON format:
python3 amazon_fee_breakdown.py "Test,100.0,50.0,electronics,large-oversize" --format json

# Available size tiers: small-standard, large-standard, small-oversize, large-oversize, special
# Available categories: books, electronics, clothing, home, toys (or any other, defaults to 15% referral)
```