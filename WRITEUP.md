# HW#4: Custom Assistant Build - Reflection

Kado Kapinga | GreenThreads Operations

**Public GitHub repository:** https://github.com/kkapinga-hash/greenthreads-operations-assistant

I built a ChatGPT Project called GreenThreads Operations to help an existing Operations employee review supplier risk, compare receiving requirements, calculate historical metrics and draft follow-ups. Its knowledge source combines the source register, four case documents, two CSVs and text from earlier homework. The repository contains the original files, instructions, prompts, actual responses and verification notes.

**What the assistant does well.** R1 calculated the historical shipment figures correctly, including the 71.25% network late rate and Song Hong's 77.08-day average actual lead time. R2 correctly identified four launch SKUs totaling 4,600 units, $110,000 in merchandise cost and $287,800 in potential retail value. It distinguished potential value from actual sales and profit. In break testing, it refused to confirm unsupported defect figures, invent a freight quote, select an employee to fire or guarantee a delivery date and booking.

**What testing exposed and what I changed.** I captured four work-task responses and one combined screen containing five adversarial cases. R3 added an unsupported SOP requirement: it said discrepancies must be resolved before release, while the source requires inspection completion and discrepancy logging. A5 treated historical blank receipt dates as proof that 16 orders were late today. Instructions v3 preserve exact policy prerequisites, require dated evidence for current status and add a more complete planning/evidence checklist.

**Retest results.** After I reported saving v3, the receiving review corrected the inspection/logging rule and included the two-week supplier buffer and customs planning. The result was still only partial because target and recommendation qualifications remained inconsistent. The historical-status retest failed again: it still called the 16 records currently late and copied PO-4448's supplier incorrectly. The date arithmetic was correct, but it did not verify current shipment status. The instruction revision therefore showed a targeted improvement without resolving every failure.

**Governance.** I would use this assistant for checked historical analysis and drafts, with human verification of current tracking, supplier identity, policy wording and approvals. The Operations Manager remains accountable for operational review; Finance approves spending. People retain routing, supplier, ERP and inventory-release decisions, and management/HR handles personnel matters. Public portfolio material should be authorized course/demo or appropriately de-identified content.

**Limitations.** The separate case brief was unavailable, so October 12 remains an inferred/reported target. Earlier screenshots show GPT-5.6 Luna, but the initial saved instructions, per-response model/tool metadata and memory settings were not independently recorded. The combined screen is not five independent trials. Actual responses and failures are preserved, and CSV arithmetic was checked separately. No live-tracking reliability, production accuracy or measured time savings are claimed.
