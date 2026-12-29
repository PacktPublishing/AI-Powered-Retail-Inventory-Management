# Policy: Safety Stock & Target Service Levels
Document ID: POL-INV-005 | Owner: Inventory Planning | Last Reviewed: Jan 2026

## Target Service Levels by ABC Class
- A-class SKUs: 98% cycle service level
- B-class SKUs: 95% cycle service level
- C-class SKUs: 90% cycle service level

XYZ variability class adjusts the safety stock multiplier applied on top of the base
service-level calculation:
- X (steady demand): standard safety factor
- Y (variable/seasonal): +25% safety stock buffer during known peak windows (see Promotions
  Calendar and festival windows in the date dimension)
- Z (intermittent/lumpy): safety stock is set using a min/max floor-and-ceiling approach rather
  than a standard normal-distribution safety-stock formula, since demand is too sparse for the
  usual formula to behave well

## Constraints That Cap the Formula
The calculated safety stock and reorder point are always capped by:
- Supplier MOQ (never order below MOQ even if the formula suggests a smaller quantity)
- Store backroom/shelf capacity (`max_stock_units` reflects this ceiling)
- Supplier weekly capacity, at the network level, when many stores reorder the same SKU
  simultaneously (e.g., ahead of a major festival)

## Review Cadence
Safety stock parameters are recalculated monthly using trailing 13-week demand and the latest
supplier lead-time actuals (see Supplier Scorecard), not left static — a supplier whose actual
lead time has drifted up should see its dependent SKUs' reorder points rise automatically at
the next monthly recalculation, not wait for a stockout to trigger a manual fix.

## Disruption Override
During an active supplier disruption event, affected SKUs are removed from the standard
safety-stock formula and handled through the disruption response workflow instead (see Supplier
Terms & Contracting Policy, Force Majeure section).
