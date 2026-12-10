# Amazon Fee Breakdown CLI

Offline-first Python CLI for Amazon resellers who check fees one item at a time on the web.

## Features

- **Referral fee calculation** by Amazon category (books: 15%, electronics: 15%, clothing: 17%, home: 15%, toys: 12%, default: 15%)
- **FBA fulfillment fee** by size tier (small-standard: $5.95, large-standard: $8.95, small-oversize: $8.95, large-oversize: $14.95, special: $15.95)
- **Variable closing fee** ($1.80 per item, most categories)
- **Minimum profitable price** calculation: the lowest price at which the seller breaks even
- **Profit at price** calculation: price minus cost minus total fees
- **CSV export** with header row
- **JSON export**
- **Offline-first**: no API keys or internet required during use
- **MIT licensed**: free to modify and redistribute

## Usage

Copy-paste commands:

```bash
# Compute fees for a single SKU (name, price, cost, category, size_tier):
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

## Output

### CSV format

```bash
sku_name,price,cost,category,size_tier,referral_fee,fba_fee,closure_fee,total_fees,min_profitable_price,profit_at_price
Widget,9.99,7.50,electronics,small-standard,1.50,5.95,1.80,9.25,17.94,-6.76
```

### JSON format

```json
[
  {
    "sku_name": "Widget",
    "price": 9.99,
    "cost": 7.5,
    "category": "electronics",
    "size_tier": "small-standard",
    "referral_fee": 1.5,
    "fba_fee": 5.95,
    "closure_fee": 1.8,
    "total_fees": 9.25,
    "min_profitable_price": 17.94,
    "profit_at_price": -6.76
  }
]
```

## Credits

Built by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026). LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.
