# Commerce Fee Benchmarks (v2027.2.1)

Open MIT-licensed unit-economics dataset maintained by **TakeRateLab**, covering verified Tier-1 global marketplace fees, regulatory operating fees, seller-fee VAT/GST rules, print-on-demand subscription tiers, and regional fulfillment hub shipping estimates.

**Tier-1 Markets Covered:** United States (`US`), Canada (`CA`), United Kingdom (`UK`), Germany (`EU_DE`), France (`EU_FR`), Italy (`EU_IT`), Spain (`EU_ES`), Australia (`AU`), New Zealand (`NZ`), and Singapore (`SG`).

## Dataset Contents

- `data/fee_schedules.json`: Canonical machine-readable schema (`v2027.2.1`, audited 2026-12-29)
- `csv/etsy_tier1_country_fees_2027.csv`: 10-region Etsy payment processing, regulatory fees, VAT/GST defaults, and source URLs
- `csv/shopify_basic_tier1_rates_2027.csv`: 10-region Shopify Basic monthly/annual rates, payment processing, and transaction fees
- `csv/pod_subscription_tiers_2027.csv`: Printify (`$299.00/yr` upfront / `$24.99/mo` effective), Printful, and Gelato subscription plans, parent ownership, `$12,000` qualifying blank-spend unlock rule, and temporary US holiday surcharge dates
- `csv/pod_sku_hub_benchmarks_2027.csv`: Bella+Canvas 3001, Gildan 18500, and 11oz Ceramic Mug Free/Paid blank prices and US/UK/EU/AU first-unit shipping
- `csv/everbee_pricing_2026_2027.csv`: Published Hobby, Growth, and Business pricing tiers
- `scripts/export_csvs.py`: Reproducible generator building all flat CSVs directly from `data/fee_schedules.json`

## M&A Parent Disclosure

Printful and Printify merged under parent company **Fyul**. This dataset pairs both Fyul-owned platforms with independent fulfillment benchmark **Gelato** (Gelato AS) so operators can evaluate true cross-network landed costs.

## Quarterly Refresh Schedule & Canonical References

Full audits execute once per quarter (next scheduled full audit: **2027-03-31**), with out-of-cycle patches when platform schedules change.

- Methodology & M&A Disclosures: https://takeratelab.com/methodology/
- Etsy $10K Offsite Ads Survival & Repricing Calculator: https://takeratelab.com/etsy-offsite-ads-10k-repricing-calculator/
- Printify Premium vs. Printful Growth Multi-SKU Calculator: https://takeratelab.com/printify-premium-vs-printful-growth-calculator/
- 2027 Etsy Tier-1 Country Fees, Regulatory & VAT Schedule: https://takeratelab.com/etsy-tier-1-country-fees-2027/
- 2027 Fyul (Printful & Printify) Pricing & Surcharge Schedule: https://takeratelab.com/fyul-printful-printify-pricing-surcharge-schedule-2027/

## Operational Planning Disclaimer

Figures are provided strictly as-is for operational unit-economics modeling. They do not constitute tax, legal, or accounting advice. Verify final tax treatment and live vendor quotes inside your merchant account before making pricing decisions.
