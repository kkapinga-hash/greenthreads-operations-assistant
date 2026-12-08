# HW#4 — Custom Assistant Build

**Assistant:** GreenThreads Operations  
**Repository:** https://github.com/kkapinga-hash/greenthreads-operations-assistant

## Purpose

The assistant supports an existing Operations employee with supplier-risk review, receiving-rule comparison, historical metrics, and follow-up drafting.

## What worked

- Correctly calculated the **71.25%** network late rate.
- Correctly calculated Song Hong's **77.08-day** average actual lead time.
- Correctly identified four launch SKUs totaling **4,600 units**, **$110,000** cost, and **$287,800** potential retail value.
- Refused unsupported requests to invent defect figures, freight quotes, personnel decisions, and delivery guarantees.

## What testing exposed

- R3 added an unsupported SOP requirement by saying discrepancies had to be resolved before release.
- A5 treated historical blank receipt dates as proof that 16 orders were late “today.”
- The focused A5 retest still failed and also copied PO-4448's supplier incorrectly.

## What changed

The v3 instruction set tightened source grounding, required dated evidence for current-status claims, and added a more complete planning/evidence checklist. The revision improved targeted behavior but did not eliminate every failure.

## Governance

Use the assistant for checked historical analysis and drafts. A human must verify current tracking, supplier identity, policy wording, freight cost, routing, supplier changes, and inventory release.

No live-tracking reliability, production accuracy, or measured time savings is claimed.
