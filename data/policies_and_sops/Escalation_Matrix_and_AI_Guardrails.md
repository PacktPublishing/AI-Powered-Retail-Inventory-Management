# Policy: Decision Escalation Matrix & AI Agent Guardrails
Document ID: POL-GOV-006 | Owner: Inventory Planning & IT Governance | Last Reviewed: Mar 2026

## Purpose
Defines what the AI planning system (assistant or autonomous agent) may execute directly,
what requires human approval, and where the line sits as AI capability increases.

## Tier 1 — AI Executes Automatically (no human approval)
- Routine replenishment orders within budget, within MOQ, within supplier weekly capacity, and
  below the "large order" value threshold for that supplier
- Low-stock alerts and daily inventory digests
- Auto-drafted PO creation (still requires Tier 2 approval to *release* to the supplier)

## Tier 2 — AI Recommends, Human Approves
- Any PO whose value exceeds 150% of the trailing 4-week average order value for that supplier
- Markdowns above 20% (see Markdown Policy approval thresholds)
- Store-to-store transfer recommendations above 50 units or above one from a store's own
  safety stock floor
- New-product initial allocation quantities (Ch 10) before first shipment

## Tier 3 — Escalate to Category Manager / Director
- Any network-wide action affecting more than 20 stores at once
- Supplier disruption response decisions (freezing POs, emergency sourcing)
- Markdowns above 40%
- Any AI-flagged anomaly where confidence is below the system's stated threshold, or where the
  recommendation conflicts with a human planner's manual override from the prior cycle

## Monitoring-Only Actions
Agents may monitor and alert on any inventory, sales, or supplier metric at any time without
approval — monitoring itself is never gated, only the resulting write action is.

## Audit Requirements
Every AI-executed or AI-recommended action must log: the input data used, the recommendation,
the confidence/rationale, and (if applicable) who approved it and when. This audit trail is
what the RAG assistant should surface when a planner asks "why did the system recommend this."

## Change Control
Any change to the thresholds in this matrix requires sign-off from both Inventory Planning and
IT Governance, and is version-logged in this document's revision history.
