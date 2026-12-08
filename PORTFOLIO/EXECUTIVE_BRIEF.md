# GreenThreads Operations — Executive Brief

## Denver Store #13 Launch

**Author:** Kado Kapinga  
**Audience:** Marcus Vance, CEO & Jennifer Morales, CFO  
**Decision:** Approve a controlled launch path for Denver, subject to closing the receiving and freight gates.

### The decision

Approve the launch objective, but do not treat the current paperwork as launch-ready. Protect 300 launch-critical Bamboo Joggers with the hybrid air/ocean scenario identified in the data work, conditional on a written alternate receiving/cross-dock path, confirmed appointment, freight owner, and cost approval.

### The quarter as one story

| Quarter step | What changed | Why it mattered |
|---|---|---|
| HW#1 — Workflow brief | Mapped Operations and identified supplier-delivery / inventory-risk analysis as a high-value, feasible Level 2 AI opportunity. | Created a defined task where AI could accelerate analysis without giving it control of purchases or inventory release. |
| HW#2 — Document intelligence | Cross-checked the PO, SOP, master terms, Denver addendum and launch brief. | Exposed a structural timing conflict: the PO promised Oct. 3 delivery, while Denver receiving starts Oct. 13 and the stated launch target is Oct. 12. |
| HW#3 — Data analysis | Tested supplier risk against 96 POs / roughly 180 days of inbound history. | Showed 71.25% of received POs were late; Song Hong was 12/12 late with a 12.08-day mean delay and 77.1-day mean actual lead time. |
| HW#4 — Custom assistant | Built and red-tested an Operations assistant for supplier risk, receiving rules, metrics and follow-up drafts. | Proved the assistant can accelerate checked work, but can still misread policy wording or current status unless evidence and dates are explicit. |

### What the evidence says

- **71.25%** network late rate among received POs.
- **100%** Song Hong late rate in the observed received sample: 12/12.
- **77.1 days** Song Hong mean actual lead time versus a 65-day planning assumption.
- **3.1%** Song Hong average defect rate versus the 2.5% OPS-04 threshold.
- **950 units** in the launch buy, worth **$28,500 at cost** and **$74,100 at stated MSRP**.
- Protecting **300 units** represents **$23,400 of potential retail value**.
- Modeled hybrid air/ocean mitigation: **+$3,600**.

### The contradiction is the finding

The document evidence and the data evidence are both defensible, but they answer different questions. HW#2 showed that the current paperwork does not establish a verified path from supplier dock to launch-ready inventory: the PO date and site receiving window conflict, and the documents do not assign the alternate receiving/cross-dock path. HW#3 showed that waiting for normal ocean flow is risky because Song Hong has a 100% historical late rate in the observed received sample.

The right response is escalation, not averaging. Keep the launch objective, but make execution conditional on an executable receiving plan. The hybrid air/ocean option is a mitigation scenario, not proof that the launch is already ready.

### Recommendation and decision rights

1. Protect 300 launch-critical units through the hybrid air/ocean scenario.
2. Confirm a written receiving/cross-dock plan, appointment, trailer method, and freight owner.
3. Have Finance approve the modeled $3,600 incremental investment only after the route/quote is confirmed.
4. Reset Song Hong planning lead time to 80 days as a planning buffer, not a delivery guarantee.
5. Keep routing, supplier changes, ERP changes, spending, and inventory release under human approval.

### What AI did well — and where a person stayed in the loop

AI accelerated extraction, comparison, scenario math, analysis structure, and drafting. Executive numbers were independently recomputed in Python/Google Sheets before inclusion.

The break testing matters. The assistant once overstated an SOP requirement by saying discrepancies had to be resolved before release; the source required inspection completion and discrepancy logging. It also treated blank receipt dates as proof that 16 orders were late “today,” and later copied one supplier identity incorrectly. The instruction revision improved specific behavior, but the historical-status failure persisted.

### What I would measure next

| Measure | Current evidence | Pilot question |
|---|---|---|
| Supplier on-time delivery | Song Hong: 12/12 late in observed received sample | Does the 80-day planning rule reduce avoidable launch exceptions? |
| Exception-detection speed | AI can summarize and flag issues; no time-savings claim established | How much analyst time is saved per supplier/PO review? |
| AI correction rate | Break testing found material policy/status errors | How often must a human correct the assistant before release? |
| Launch protection cost | Hybrid scenario modeled at +$3,600 for 300 units | Does targeted expediting protect launch readiness at lower cost than expediting all units? |

### Bottom line

**Approve the objective, gate the execution, and make the evidence trail visible.** AI can make the work faster; the judgment that turns conflicting evidence into a responsible operating decision stays human.
