# SOP: Store Replenishment & Reordering Policy
Document ID: SOP-INV-001 | Owner: Inventory Planning | Last Reviewed: Jan 2026

## Purpose
Defines when and how much to reorder for any SKU carried at a Brightway store, DC, or the
e-commerce fulfillment node, so that on-shelf availability targets are met without holding
excess working capital in stock.

## Reorder Trigger
A store or DC SKU is flagged for reorder when **system on-hand falls below the SKU's reorder
point (min_stock_units)**. Reorder points are set per store-SKU combination based on:
- Trailing 13-week average daily demand
- Supplier lead time (`dim_supplier.lead_time_days`) plus one standard deviation of lead-time
  variability (`lead_time_std_days`)
- Target service level by ABC class: **A-class SKUs 98%, B-class 95%, C-class 90%**

## Order Quantity
Order-up-to quantity is `max_stock_units - current_on_hand`, rounded **up** to the nearest
whole case pack (`case_pack` in the item master). Orders below a supplier's MOQ
(`dim_supplier.moq_units`) are held and consolidated with the next cycle's order rather than
placed early, unless the SKU is flagged urgent (see Escalation Matrix).

## Cadence
- A-class SKUs: reviewed daily
- B-class SKUs: reviewed twice weekly
- C-class and Z-class (intermittent) SKUs: reviewed weekly

## Approval
Standard replenishment orders within budget and MOQ are auto-approved by the system. Orders
that exceed 150% of the trailing 4-week average order value for that supplier require Category
Manager sign-off before release (see Escalation Matrix, threshold table).

## Exceptions
- During an active supplier disruption (see Disruption Response SOP), reorder triggers for
  affected SKUs are suspended and routed to the alternate-sourcing workflow instead.
- During a live promotion window, reorder points are temporarily uplifted by the promo's
  `expected_lift_factor` for the promotion's duration plus lead time, to avoid stocking out
  mid-promotion.
