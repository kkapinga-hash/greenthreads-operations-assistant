# HW#1 — Functional / AI Opportunity Brief

AI Opportunity Brief

GreenThreads — Operations

Prepared for a hiring manager | Focus: practical AI value, workflow fit, and responsible deployment

## 1. Function and Company Context

Operations at GreenThreads is responsible for moving sustainable apparel from suppliers to customers reliably, efficiently, and with the right amount of inventory available at the right time. The function coordinates purchasing and supplier follow-up, inbound receiving, inventory accuracy, warehouse or fulfillment activity, order exceptions, shipping, returns, and product-quality feedback. Because GreenThreads competes on both customer experience and sustainability, operations must also avoid unnecessary overstock, expedited shipping, and preventable returns that create cost and waste.

## 2. Workflow Map

| Cadence | Core activities | What good looks like |
|---|---|---|
| Daily | Monitor open orders, stock levels, late shipments, receiving discrepancies, fulfillment exceptions, and returns. | Orders flow with few exceptions; inventory records stay current; problems are surfaced early. |
| Weekly | Review demand and inventory by SKU, supplier performance, return reasons, fulfillment KPIs, backorders, and promotions. | Replenishment and issue priorities are clear; teams act on trends instead of isolated anecdotes. |
| Quarterly | Reforecast demand, evaluate supplier scorecards, review capacity and service targets, analyze inventory health, and identify process-improvement projects. | Inventory and capacity plans support sales goals while limiting excess stock, cost, and waste. |

## 3. AI Opportunities

**Recommendation:** Start with AI-assisted demand/inventory analysis and returns analysis. Both are high-impact, feasible Level 2 opportunities. Keep replenishment automation as a later Level 3 step after pilots prove accuracy and controls.

| # | Opportunity | Level | Impact | Feasibility | Why it matters |
|---|---|---|---|---|---|
| 1 | Forecast SKU demand and flag inventory risk | 2 | High | High | Fewer stockouts and less excess inventory |
| 2 | Analyze returns and quality patterns | 2 | High | High | Faster detection of sizing, defect, or description issues |
| 3 | Draft weekly operations KPI summaries | 1 | Medium | High | Less manual reporting |
| 4 | Summarize supplier delays and open issues | 1 | Medium | High | Faster follow-up and clearer escalation |
| 5 | Prioritize fulfillment exceptions by urgency | 2 | High | Medium | Focus staff on orders most likely to miss service targets |
| 6 | Predict supplier late-delivery risk | 2 | High | Medium | Earlier mitigation and better planning |
| 7 | Automate replenishment workflow within limits | 3 | High | Low-Med. | Higher throughput, but only after strong controls and validation |

## 4. Guardrails and Local Rules

| Risk | Owner | Rule | Mitigation / control |
|---|---|---|---|
| Sensitive supplier, pricing, customer, or order data exposed through AI tools | Executive guardrail | Only company-approved AI systems may receive confidential or personally identifiable data. | Access controls, retention standards, approved integrations, training |
| Incorrect purchase recommendation | Operations local rule | AI may recommend replenishment, but a human must approve orders above defined quantity or dollar thresholds. | Recommendation-only pilot; compare forecast error and override rates |
| Return-analysis misclassification | Operations local rule | Do not act on AI summaries alone when safety, quality, or supplier corrective action is involved. | Weekly human review samples; retain source comments and escalate anomalies |

## 5. Verification and Recommendation

Pilot estimates for time savings are assumptions, not historical GreenThreads results. The recommended path is two Level 2 pilots in demand/inventory risk analysis and returns-pattern analysis, with Level 1 reporting/follow-up support immediately and Level 3 replenishment automation deferred until data quality, approval thresholds, monitoring, and reliability are demonstrated.

**Core principle:** AI should accelerate a defined Operations task while human owners retain accountability for consequential decisions.
