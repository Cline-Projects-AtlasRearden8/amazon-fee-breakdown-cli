"""Pytest tests for the Amazon Fee Breakdown CLI."""

import json
import pytest

from amazon_fee_breakdown import parse_sku, compute_fees, export_csv, export_json


def test_parse_sku_valid():
    """Valid SKU parsing should return a dict with expected keys."""
    result = parse_sku("Widget,9.99,7.5,electronics,small-standard")
    assert result is not None
    assert result["name"] == "Widget"
    assert result["price"] == 9.99
    assert result["cost"] == 7.5
    assert result["category"] == "electronics"
    assert result["size_tier"] == "small-standard"


def test_parse_sku_minimal():
    """Minimal SKU (name, price, cost) should default category and size tier."""
    result = parse_sku("Gadget,19.99,12.0")
    assert result is not None
    assert result["name"] == "Gadget"
    assert result["price"] == 19.99
    assert result["cost"] == 12.0
    assert result["category"] == "default"
    assert result["size_tier"] == "small-standard"


def test_parse_sku_invalid():
    """Invalid SKU should return None."""
    assert parse_sku("") is None
    assert parse_sku("OnlyOne") is None
    assert parse_sku("A,B") is None


def test_compute_fees_basic():
    """Fee computation should include all fee types and min profitable price."""
    parsed = parse_sku("Widget,9.99,7.5,electronics,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    assert "referral_fee" in fees
    assert "fba_fee" in fees
    assert "closure_fee" in fees
    assert "total_fees" in fees
    assert "min_profitable_price" in fees
    assert "sku_name" in fees
    assert fees["sku_name"] == "Widget"


def test_referral_fee_electronics():
    """Referral fee for electronics should be 15%."""
    parsed = parse_sku("Test,100.0,50.0,electronics,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    # 100 * 0.15 = 15.0
    assert fees["referral_fee"] == 15.0


def test_referral_fee_books():
    """Referral fee for books should be 15%."""
    parsed = parse_sku("Test,100.0,50.0,books,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    assert fees["referral_fee"] == 15.0


def test_referral_fee_clothing():
    """Referral fee for clothing should be 17%."""
    parsed = parse_sku("Test,100.0,50.0,clothing,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    # 100 * 0.17 = 17.0
    assert fees["referral_fee"] == 17.0


def test_fba_fee_small_standard():
    """FBA small-standard tier fee."""
    parsed = parse_sku("Test,100.0,50.0,electronics,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    assert fees["fba_fee"] == 5.95


def test_fba_fee_large_oversize():
    """FBA large-oversize tier fee."""
    parsed = parse_sku("Test,100.0,50.0,electronics,large-oversize")
    assert parsed is not None
    fees = compute_fees(parsed)
    assert fees["fba_fee"] == 14.95


def test_closure_fee():
    """Closure fee should be $1.80."""
    parsed = parse_sku("Test,100.0,50.0,electronics,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    assert fees["closure_fee"] == 1.80


def test_min_profitable_price():
    """Minimum profitable price calculation.

    For a $100 item with 15% referral, $5.95 FBA, $1.80 closure:
    min_price = (50 + 5.95 + 1.80) / (1 - 0.15) = 57.75 / 0.85 = 67.94
    """
    parsed = parse_sku("Test,100.0,50.0,electronics,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    # (50 + 5.95 + 1.80) / (1 - 0.15) = 57.75 / 0.85 ≈ 67.94
    assert fees["min_profitable_price"] == 67.94


def test_profit_at_price():
    """Profit at the given price should be price - cost - total_fees."""
    parsed = parse_sku("Test,9.99,7.5,electronics,small-standard")
    assert parsed is not None
    fees = compute_fees(parsed)
    # total_fees = 9.99*0.15 + 5.95 + 1.80 = 1.4985 + 5.95 + 1.80 = 9.2485 → 9.25
    # profit = 9.99 - 7.5 - 9.25 = -6.76 (loss)
    assert fees["profit_at_price"] == pytest.approx(-6.76)


def test_export_csv():
    """CSV export should produce correct headers and values."""
    from amazon_fee_breakdown import export_csv
    results = [
        {
            "sku_name": "Widget",
            "price": 9.99,
            "cost": 7.5,
            "category": "electronics",
            "size_tier": "small-standard",
            "referral_fee": 1.50,
            "fba_fee": 5.95,
            "closure_fee": 1.80,
            "total_fees": 9.25,
            "min_profitable_price": 67.94,
            "profit_at_price": -6.76,
        }
    ]
    csv_str = export_csv(results)
    assert "sku_name" in csv_str  # header row includes sku_name
    assert "Widget" in csv_str
    assert "1.50" in csv_str


def test_export_json():
    """JSON export should produce valid JSON."""
    from amazon_fee_breakdown import export_json
    results = [
        {
            "sku_name": "Widget",
            "price": 9.99,
            "cost": 7.5,
            "category": "electronics",
            "size_tier": "small-standard",
            "referral_fee": 1.50,
            "fba_fee": 5.95,
            "closure_fee": 1.80,
            "total_fees": 9.25,
            "min_profitable_price": 67.94,
            "profit_at_price": -6.76,
        }
    ]
    json_str = export_json(results)
    parsed = json.loads(json_str)
    assert len(parsed) == 1
    assert parsed[0]["sku_name"] == "Widget"