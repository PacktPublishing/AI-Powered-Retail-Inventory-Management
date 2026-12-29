# SOP: Cycle Counting & Shrink Investigation
Document ID: SOP-INV-003 | Owner: Loss Prevention & Inventory Control | Last Reviewed: Jan 2026

## Purpose
Keeps system inventory records aligned with physical stock, and surfaces shrink patterns early.

## Count Cadence
- A-class SKUs: counted monthly
- B-class SKUs: counted quarterly
- C-class SKUs: counted twice yearly, or on-demand if repeated variance is flagged

Each store runs a rolling quarterly cycle count covering a sample of its assortment (typically
25% of active SKUs per quarter), so that the full assortment is touched at least once a year
even for slow-moving C-class items.

## Variance Thresholds
A count line is auto-accepted (system quantity updated to physical quantity, no investigation
needed) when the variance is within **+/-3% of system quantity**. Variance beyond that
threshold routes to investigation with one of the standard shrink reason codes:
- Theft suspected
- Damage / expiry write-off
- Admin / data entry error
- Vendor shortage on receipt (received less than the ASN/invoice claimed)
- Misplacement between stores (see Store Transfers log)
- No discrepancy (count confirmed correct after recount)

## Negative and Phantom Inventory
System-negative inventory (system shows fewer than zero units on hand) is never physically
possible and always indicates a data or process error — most commonly a missed receipt, a
duplicate sale scan, or a transfer posted to the wrong store. These are flagged as **phantom
inventory** and must be corrected within 48 hours; they are not routed through the standard
shrink-reason workflow because they are not real stock loss.

## Escalation
Any single SKU-store combination with variance beyond 15% in two consecutive cycle counts is
escalated to Loss Prevention for a targeted investigation (CCTV review, access log review)
rather than being logged as routine shrink.

## Reporting Cadence
Store-level shrink rate (physical vs. system, network-wide) is reported monthly to Store
Operations and quarterly to the Merchandising Director, broken out by shrink reason code.
