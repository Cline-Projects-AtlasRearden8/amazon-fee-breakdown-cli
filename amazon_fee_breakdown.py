"""Amazon Fee Breakdown CLI for Resellers.

Offline-first Python CLI that computes referral, FBA, and closure fees per SKU,
determines minimum profitable price, and exports CSV/JSON tables.

Usage:
    amazon-fee-breakdown "Widget,9.99,7.5,Small" --format csv
    amazon-fee-breakdown "Widget,15.99,8.2,Medium" --format json
"""

import argparse
import json
import sys
from typing import Optional


# Referral fee percentages by Amazon category (approximate)
REFERRAL_FEES = {
    "books": 0.15,
    "electronics": 0.15,
    "clothing": 0.17,
    "home": 0.15,
    "toys": 0.12,
    "default": 0.15,
}

# FBA fulfillment fees by size tier (2026 approximate, in USD)
FBA_FEES = {
    "small-standard": 5.95,
    "large-standard": 8.95,
    "small-oversize": 8.95,
    "large-oversize": 14.95,
    "special": 15.95,
    "default": 5.95,
}

# Variable closing fee (most categories)
CLOSURE_FEE = 1.80


def parse_sku(sku_input: str) -> Optional[dict]:
    """Parse a SKU input string: 'NAME,PRICE,COST,SIZE_TIER' or 'NAME,PRICE,COST,CATEGORY,SIZE_TIER'.

    Size tier options: small-standard, large-standard, small-oversize, large-oversize, special
    Category options: books, electronics, clothing, home, toys, or any other (defaults to 15%)
    """
    parts = [p.strip() for p in sku_input.split(",")]
    # Accept 3 parts (NAME,PRICE,COST), 4 parts (NAME,PRICE,COST,CATEGORY), or 5 parts (NAME,PRICE,COST,CATEGORY,SIZE_TIER)
    if len(parts) < 3 or len(parts) > 5:
        return None

    name = parts[0]
    try:
        price = float(parts[1])
        cost = float(parts[2])
    except ValueError:
        return None

    category = parts[3].lower() if len(parts) >= 4 else "default"
    size_tier = parts[4].lower() if len(parts) == 5 else "small-standard"

    return {
        "name": name,
        "price": price,
        "cost": cost,
        "category": category,
        "size_tier": size_tier,
    }


def compute_fees(parsed: dict) -> dict:
    """Compute all fees and minimum profitable price for a parsed SKU entry."""
    price = parsed["price"]
    cost = parsed["cost"]
    category = parsed["category"]
    size_tier = parsed["size_tier"]

    referral_pct = REFERRAL_FEES.get(category, REFERRAL_FEES["default"])
    referral_fee = price * referral_pct

    fba_fee = FBA_FEES.get(size_tier, FBA_FEES["default"])

    closure_fee = CLOSURE_FEE

    total_fees = referral_fee + fba_fee + closure_fee

    # Minimum profitable price calculation:
    # price - cost - (price * referral_pct) - fba_fee - closure_fee >= 0
    # price * (1 - referral_pct) >= cost + fba_fee + closure_fee
    # price >= (cost + fba_fee + closure_fee) / (1 - referral_pct)
    if referral_pct >= 1.0:
        min_price = float("inf")
    else:
        min_price = (cost + fba_fee + closure_fee) / (1 - referral_pct)

    return {
        "sku_name": parsed["name"],
        "price": price,
        "cost": cost,
        "category": category,
        "size_tier": size_tier,
        "referral_fee": round(referral_fee, 2),
        "fba_fee": round(fba_fee, 2),
        "closure_fee": round(closure_fee, 2),
        "total_fees": round(total_fees, 2),
        "min_profitable_price": round(min_price, 2),
        "profit_at_price": round(price - cost - total_fees, 2),
    }


def export_csv(results: list[dict]) -> str:
    """Export results as CSV string with header row."""
    if not results:
        return ""
    fields = results[0].keys()
    lines = [",".join(fields)]  # header row
    for result in results:
        formatted = []
        for field in fields:
            value = result.get(field, "")
            if isinstance(value, float):
                formatted.append(f"{value:.2f}")
            else:
                formatted.append(str(value))
        lines.append(",".join(formatted))
    return "\n".join(lines)


def export_json(results: list[dict]) -> str:
    """Export results as JSON string."""
    return json.dumps(results, indent=2)


def main(argv: Optional[list] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute Amazon fees and minimum profitable price per SKU."
    )
    parser.add_argument(
        "sku_input",
        nargs="+",
        help="SKU entries in format: NAME,PRICE,COST,[CATEGORY],[SIZE_TIER]",
    )
    parser.add_argument(
        "--format",
        choices=["csv", "json"],
        default="csv",
        help="Output format (default: csv)",
    )
    args = parser.parse_args(argv)

    results = []
    for entry in args.sku_input:
        parsed = parse_sku(entry)
        if parsed is None:
            print(
                f"Error: invalid SKU format: '{entry}'. Expected: NAME,PRICE,COST,[CATEGORY],[SIZE_TIER]",
                file=sys.stderr,
            )
            return 1
        result = compute_fees(parsed)
        results.append(result)

    if args.format == "csv":
        output = export_csv(results)
    else:
        output = export_json(results)

    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())