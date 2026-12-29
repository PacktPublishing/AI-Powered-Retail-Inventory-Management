# Policy: Supplier Terms & Contracting Standards
Document ID: POL-SUP-001 | Owner: Procurement | Last Reviewed: Mar 2026

## Standard Commercial Terms
Every supplier agreement on file specifies, at minimum:
- **Lead time** (days from PO acknowledgment to dock delivery) and an agreed lead-time
  variability band; suppliers consistently outside their stated band are flagged at scorecard
  review (see Supplier Scorecard section below).
- **MOQ (Minimum Order Quantity)** per SKU or per order, below which Brightway either pays a
  small-order surcharge or consolidates the order with the next cycle.
- **Price break tiers** — standard structure is a first break at 500 units (typically 3% off
  list) and a second break at 2,000 units (typically 7% off list); larger volume commitments
  are negotiated case by case.
- **Payment terms** — standard is Net 30; strategic/high-volume suppliers may be moved to
  Net 45 or Net 60 in exchange for price concessions.
- **Weekly capacity** — the supplier's stated maximum weekly output for Brightway's SKUs; used
  as a hard constraint in the order-optimization step (see Ch 9 model), never exceeded even if
  the calculated optimal order is higher.

## Supplier Scorecard & Risk Tiers
Suppliers are reviewed monthly on:
- **OTIF (On-Time-In-Full)** — target 95%+ for Tier-1 (strategic) suppliers, 90%+ for others
- **Defect rate** — target under 2%
- **Fill rate** — target 95%+

A supplier is moved to **Watch status** if OTIF drops below 85% for two consecutive months, or
defect rate exceeds 5% in any month. Watch-status suppliers require a dual-sourcing plan to be
drafted within 30 days (see Bridge item-supplier file for existing dual-sourced SKUs).

## Force Majeure / Disruption Handling
If a supplier notifies Brightway of an inability to deliver (factory incident, regulatory
issue, raw material shortage, etc.), Procurement:
1. Freezes new POs to that supplier for the affected SKUs immediately
2. Identifies alternate/secondary suppliers already on file for those SKUs
3. Where no secondary supplier exists, escalates to Category Manager for emergency sourcing
4. Logs the event, affected SKUs, and estimated resumption date for downstream inventory and
   allocation planning to consume

## Renewal & Review
All supplier agreements are reviewed annually; any supplier with a reliability score below 0.80
at renewal is either renegotiated with tighter terms or transitioned out over two quarters.
