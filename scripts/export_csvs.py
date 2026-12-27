#!/usr/bin/env python3
"""Export flat CSV benchmark tables from data/fee_schedules.json."""

import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FS = json.loads((ROOT / "data" / "fee_schedules.json").read_text(encoding="utf-8"))
CSV_DIR = ROOT / "csv"
CSV_DIR.mkdir(parents=True, exist_ok=True)

# 1. Etsy Tier-1 Country Fees
with (CSV_DIR / "etsy_tier1_country_fees_2027.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["region", "currency", "payment_fee_pct", "payment_fee_intl_pct", "payment_fee_fixed_local", "regulatory_operating_fee_pct", "supports_vat_gst_toggle", "default_vat_gst_pct", "payment_fee_vat_exempt", "source_url"])
    for rk, reg in FS["etsy_core"]["regions"].items():
        w.writerow([
            rk, reg["currency"], reg["payment_fee_pct"],
            reg.get("payment_fee_intl_pct", reg["payment_fee_pct"]),
            reg["payment_fee_fixed_local"], reg["regulatory_operating_fee_pct"],
            reg["supports_vat_gst_toggle"], reg["default_vat_gst_pct"],
            reg["payment_fee_vat_exempt"], reg["source_url"],
        ])

# 2. POD Subscription Tiers
pod = FS["pod_providers"]
with (CSV_DIR / "pod_subscription_tiers_2027.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["provider", "parent_company", "free_monthly_usd", "paid_monthly_usd", "paid_annual_effective_monthly_usd", "paid_annual_billed_usd", "free_unlock_threshold_usd", "holiday_surcharge_usd", "holiday_surcharge_end", "source_url"])
    w.writerow(["printify", pod["printify"]["parent_company"], pod["printify"]["free_monthly_usd"], pod["printify"]["premium_monthly_usd"], pod["printify"]["premium_annual_effective_monthly_usd"], pod["printify"]["premium_annual_billed_usd"], "", "", "", pod["printify"]["source_url"]])
    w.writerow(["printful", pod["printful"]["parent_company"], pod["printful"]["free_monthly_usd"], pod["printful"]["growth_monthly_usd"], "", "", pod["printful"]["growth_free_unlock_threshold_usd"], pod["printful"]["us_holiday_surcharge"]["amount_usd"], pod["printful"]["us_holiday_surcharge"]["active_end"], pod["printful"]["growth_source_url"]])
    w.writerow(["gelato", pod["gelato"]["parent_company"], pod["gelato"]["free_monthly_usd"], "", "", "", "", "", "", pod["gelato"]["source_url"]])

# 3. POD 3-SKU Hub Benchmarks
with (CSV_DIR / "pod_sku_hub_benchmarks_2027.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["provider", "parent_company", "sku_key", "sku_label", "verification_tier", "free_blank_usd", "paid_blank_usd", "ship_us_usd", "ship_uk_usd", "ship_eu_usd", "ship_au_usd"])
    for pkey in ("printify", "printful", "gelato"):
        pobj = pod[pkey]
        for sk, sv in pobj["skus"].items():
            sh = sv["first_unit_shipping_usd"]
            w.writerow([pkey, pobj["parent_company"], sk, sv["label"], sv["verification_tier"], sv["free_blank_usd"], sv["paid_blank_usd"], sh["US"], sh["UK"], sh["EU"], sh["AU"]])

# 4. EverBee Pricing
eb = FS["seller_tools"]["everbee"]
with (CSV_DIR / "everbee_pricing_2026_2027.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["plan", "monthly_usd", "annual_billed_usd", "annual_effective_monthly_usd", "source_url"])
    w.writerow(["Hobby", eb["hobby_monthly_usd"], 0.0, 0.0, eb["source_url"]])
    w.writerow(["Growth", eb["growth_monthly_usd"], eb["growth_annual_billed_usd"], round(eb["growth_annual_billed_usd"]/12, 2), eb["source_url"]])
    w.writerow(["Business", eb["business_monthly_usd"], eb["business_annual_billed_usd"], eb["business_annual_effective_monthly_usd"], eb["source_url"]])

print("Exported 4 CSVs to", CSV_DIR)
