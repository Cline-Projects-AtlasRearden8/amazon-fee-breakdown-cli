# Status: Amazon Fee Breakdown CLI

## What Was Built

Python CLI tool for Amazon resellers to compute fees per SKU offline-first:

- **Referral fee calculation** by Amazon category (books: 15%, electronics: 15%, clothing: 17%, home: 15%, toys: 12%, default: 15%)
- **FBA fulfillment fee** by size tier (small-standard: $5.95, large-standard: $8.95, small-oversize: $8.95, large-oversize: $14.95, special: $15.95, default: $5.95)
- **Variable closing fee** ($1.80 per item, most categories)
- **Minimum profitable price** calculation: the lowest price at which the seller breaks even given cost, fees, and referral percentage
- **Profit at price** calculation: price minus cost minus total fees
- **CSV export** with header row
- **JSON export**

### Files Created

| File | Description |
|---|---|
| `amazon_fee_breakdown.py` | Main CLI module (147 lines) |
| `tests/test_fees.py` | 14 pytest tests covering all functionality |
| `README.md` | Usage section with copy-paste commands, credits Asdale Dynamics, LLC |
| `LICENSE` | MIT License with copyright (c) 2026 Asdale Dynamics, LLC |
| `STATUS.md` | This file |

## How to Run

```bash
# Compute fees for a single SKU:
python3 amazon_fee_breakdown.py "Widget,9.99,7.5,electronics,small-standard"

# Output JSON format:
python3 amazon_fee_breakdown.py "Test,100.0,50.0,electronics,large-oversize" --format json

# Multiple SKUs in one call:
python3 amazon_fee_breakdown.py "Widget,9.99,7.5,electronics,small-standard" "Gadget,19.99,12.0,books,large-standard"
```

### CLI arguments:

- **positional arg**: SKU entry in format `NAME,PRICE,COST,[CATEGORY],[SIZE_TIER]`
- `--format`: csv (default) or json
- Multiple SKU entries can be passed as separate positional arguments

### Available size tiers: small-standard, large-standard, small-oversize, large-oversize, special
### Available categories: books, electronics, clothing, home, toys (or any other, defaults to 15% referral)

## Verification Results

- **14/14 pytest tests pass** (`python3 -m pytest tests/ -v`)
- **CLI CSV output**: `sku_name,price,cost,category,size_tier,referral_fee,fba_fee,closure_fee,total_fees,min_profitable_price,profit_at_price`
- **CLI JSON output**: Valid JSON with all computed fields
- **Fee calculations verified**:
  - Electronics at $100 with small-standard FBA: referral=$15.00, FBA=$5.95, closure=$1.80, total=$22.75, min profitable=$67.94
  - Large-oversize at $100: FBA=$14.95, min profitable=$78.53
  - Clothing at 17% referral: referral=$17.00 on $100 item
  - Minimum profitable price formula: `(cost + fba_fee + closure_fee) / (1 - referral_pct)`
  - Profit at price formula: `price - cost - total_fees`

## Known Gaps

- Fee percentages and FBA tiers are approximate (2026 rates, may not match current Amazon rates exactly)
- Only supports standard Amazon categories; niche categories default to 15% referral
- No support for weight-based Fees (sizes mapped to tiers manually)
- No integration with Amazon's official fee API (offline-first by design)
- Minimum profitable price assumes a single unit; bulk pricing not modeled
