Problem: Amazon resellers sourcing inventory at thrift stores or clearance sales must manually check each SKU's fees (referral, FBA, closure) on Amazon's web calculator to determine profitability, wasting 5-10 minutes per item with no way to quickly batch-evaluate or set a minimum profitable price threshold.

Who: Independent Amazon marketplace resellers, particularly those flipping discounted retail products, who need to rapidly evaluate dozens of SKUs daily without paying for expensive inventory software.

Today: They visit Amazon's Fee Calculator page, enter each SKU individually, copy the resulting fees into a spreadsheet, and manually calculate whether the purchase price plus fees allow for a desired margin. This is tedious, error-prone, and prevents quick sourcing decisions at scale.

Alternatives: 1) Amazon's official Fee Calculator (web-only, internet required, no export, no minimum price threshold); 2) Third-party seller tools like Jungle Scout or Helium 10 (expensive subscription, web-based, feature-overkill for simple fee checking). Neither offers offline per-SKU fee computation with a minimum profitable price export.

Why this wins: A lightweight, offline-first Python CLI that computes all fee types per SKU, automatically determines the minimum profitable price, and exports results to CSV/JSON format without requiring API keys, internet access after setup, or recurring subscriptions.

VERDICT: BUILD