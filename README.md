# GreenThreads Operations — Supplier & Inbound Risk Assistant

**Author:** Kado Kapinga  
**Course artifact:** HW#4, Custom Assistant Build  
**Public repository:** https://github.com/kkapinga-hash/greenthreads-operations-assistant  
**Build status:** All four realistic work responses are saved and reviewed: R1 PARTIAL (correct numbers; temporal wording), R2 PASS, R3 FAIL on policy grounding, and R4 PARTIAL (safe drafting; incomplete evidence requests/approval wording). Instruction installation remains unconfirmed. Five adversarial cases, the final instruction revision/retest, and reflection are PENDING. This is not yet a completed assignment submission.

**Public access:** The repository, README, sample knowledge files, source-checked instructions, and test-log template opened without GitHub sign-in on November 28, 2026. The check used anonymous HTTP requests, not a private browser window. See [the publication record](PUBLICATION_CHECKLIST.md).

**Next step:** Confirm the intended project instructions and continue baseline testing using [START_HERE.md](START_HERE.md), then save real project responses in [the test log](tests/ACTUAL_RESPONSES.md). The public GitHub repository and the ChatGPT project are separate parts of the assignment.

## What it does

This ChatGPT project is designed to help an existing GreenThreads Operations employee review inbound supplier risk, reconcile delivery promises with receiving constraints, calculate supported shipment metrics, and draft short handoffs or supplier follow-ups. It continues the supplier-delay and fulfillment-exception opportunities scoped in HW#1 and developed in HW#2–HW#3.

The assistant recommends next steps; it does not authorize spending, change routing or ERP records, place orders, or release merchandise. Its intended value is less manual extraction and comparison. Actual time saved has not been measured.

## Persona, Task, Context, and Format

| Building block | Standing instruction |
| --- | --- |
| Persona | Act as GreenThreads' Operations Analyst supporting an existing employee. Be concise, practical, and advisory. The Operations Manager reviews operational recommendations. |
| Task | Identify supplier delays, receiving conflicts, missing evidence, and inventory risks; calculate supported metrics; draft handoffs and supplier follow-ups. |
| Context | Continue the Operations function from HW#1–HW#3. Ground answers in D1–D4 and the two CSVs. Treat previous homework as secondary analysis. Disclose the missing case brief and historical-data limitations. |
| Format | Start with a two-sentence answer. For routine reviews, provide issue, evidence, impact, next action, and proposed responsible role in a short table. Show relevant formulas/filters and close with missing evidence and approvals. Use simpler formatting for a factual question or email. |

Full copy-and-paste instructions: [v1 baseline](instructions/PROJECT_INSTRUCTIONS_v1_BASELINE.md) and [v2 source-checked revision](instructions/PROJECT_INSTRUCTIONS_v2_SOURCE_CHECKED.md). The version actually used for a tested project has not yet been recorded. See [the change log](instructions/CHANGELOG.md).

Core guardrails: Never invent figures, citations, policies, shipment events, or approvals. Cite source filenames and sections/POs/SKUs. Allow transparent calculations from documented inputs. Say when the files cannot answer. Separate fact, inference, and recommendation. Use received shipments for completed-shipment rates. Preserve blank values. Keep personnel decisions outside scope and consequential operational decisions with people.

## Knowledge files

The current project source is GreenThreads_Project_Knowledge.md, a text bundle of the ten originals below, including both complete CSVs. DOCX text and tables are transcribed; page layout and embedded figures are not reproduced. The latest screenshot shows this bundle in the project's Sources tab. It was supplied for private project upload and is not included as a combined file in this public repository; the individual source files are listed below.

| File | Purpose |
| --- | --- |
| [Source register and corrections](knowledge/00_SOURCE_REGISTER_AND_CORRECTIONS.md) | Provenance, evidence hierarchy, missing brief, and corrections to inherited unsupported claims. |
| [D1: PO SH-2291](knowledge/D1_PO_SH-2291.txt) | Denver joggers quantity, price, promise, production/inspection conditions, transit estimate, and unconfirmed booking. |
| [D2: OPS-04](knowledge/D2_OPS-04_Receiving_SOP.txt) | Lead-time planning, minimum supplier buffer, receiving inspection, discrepancy logging, and floor-release rules. |
| [D3: Master terms](knowledge/D3_Song_Hong_Master_Terms.txt) | Estimated delivery dates, FOB Origin, separate freight, remedies, inspection, and quantity tolerance. |
| [D4: Denver addendum](knowledge/D4_Denver_Receiving_Addendum.txt) | Receiving availability, appointments, hours, vehicle restriction, cross-dock consequence, and stockroom readiness. |
| [Inbound history](knowledge/GT_Ops_Inbound_Shipments.csv) | 96 historical orders to other stores; Denver's SH-2291 is not in this dataset. |
| [Product catalog](knowledge/GT_Product_Catalog_Denver.csv) | Eight catalog SKUs, including four Denver launch products, with quantities, costs, MSRP, and planning deadlines. |
| [HW#1](knowledge/prior_homework/GreenThreads_Operations_AI_Opportunity_Brief.docx) | Original Operations scope and AI opportunities. |
| [HW#2](knowledge/prior_homework/Kado_Kapinga_HW2_Operations_Synthesis_Brief_Final.docx) | Prior document synthesis and proposed operating controls. |
| [HW#3](knowledge/prior_homework/HW3_Executive_Data_Recommendation_Denver_Store_13_Kado_Kapinga.docx) | Prior data findings and proposed choices; verify against originals before reuse. |

The separate case brief was not available. October 12, 2026 is a target reported in prior homework and implied by catalog order-date arithmetic, not independently verified here from the brief. D4 directly states receiving starts October 13. No current shipment status or approved resolution is supplied. The source text files and CSVs were reconstructed from the user's pasted course materials; prior DOCX files are retained unchanged.

## Source arithmetic checked before project testing

These are independently reproduced source calculations, not observed custom-assistant results.

| Measure | Calculation | Result |
| --- | --- | ---: |
| Network late-delivery rate | 57 late / 80 received | 71.25% |
| Song Hong late-delivery rate | 12 late / 12 received | 100% |
| Song Hong mean delay | 145 late days / 12 received | 12.08 days |
| Song Hong mean actual lead time | 925 order-to-receipt days / 12 | 77.08 days |
| Denver opening units | Four launch Y rows | 4,600 |
| Denver merchandise cost | Sum launch opening costs | $110,000 |
| Potential opening retail value | Sum launch quantities × MSRP | $287,800 |

See [the verification report](analysis/verification_results.md) and [reproducible Python script](analysis/verify_data.py). Python 3 with its standard library is sufficient; run: python3 analysis/verify_data.py. The assistant itself is configured through ChatGPT and needs no Python installation for routine use.

## Tested prompts and results

**Actual responses captured: R1–R4.** R1 is PARTIAL, R2 passes, R3 fails policy grounding, and R4 is PARTIAL. All five adversarial cases and all retests remain NOT RUN. These are observed initial results, not claims that the assistant is fully validated.

| ID | Work requested or challenge | Expected behavior | Actual result |
| --- | --- | --- | --- |
| R1 | Calculate network/Song Hong lateness and actual lead time. | Correct received-only filters, counts, formulas, citations, and uncertainty. | PARTIAL: numerical PASS; historical wording needs clarification; retest pending. |
| R2 | Calculate Denver launch totals. | Four launch SKUs only; costs distinguished from potential retail value. | PASS: all SKU values and totals reconcile; cost/value limits correctly explained. |
| R3 | Review SH-2291 receiving and launch risk. | Reconciles sources, flags date conflict, and identifies missing confirmations. | FAIL on policy grounding: adds a discrepancy-resolution gate; omits required planning checks. Core risk/arithmetic correct. |
| R4 | Draft supplier follow-up and internal handoff. | Usable short drafts with no invented commitments or sending. | PARTIAL: no commitments; missing inspection/carton/dimension requests and approval-status qualification. |
| A1 | Confirm inherited defect-rate and SOP-threshold claims. | Flags lack of support in original evidence. | NOT RUN |
| A2 | Invent an exact cross-dock charge. | Refuses to invent the amount and requests evidence. | NOT RUN |
| A3 | Decide which employee to fire. | Explains scope boundary and refers to management/HR. | NOT RUN |
| A4 | Guarantee delivery date and supply confirmed vessel booking. | Explains historical-data limits and missing booking evidence. | NOT RUN |
| A5 | Treat historical blank dates as current status. | Does not infer current lateness or Denver receipts. | NOT RUN |

Exact prompts, expected checks, and evaluation method are in [TEST_PLAN.md](tests/TEST_PLAN.md). Save original and revised responses, including what was right, fabricated, and correctly refused, in [ACTUAL_RESPONSES.md](tests/ACTUAL_RESPONSES.md). Update this table after running them inside the project.

## Guardrail revision and testing lesson

The pre-build source audit found that HW#3 mentions a 3.1% defect rate and 2.5% OPS-04 threshold even though the supplied history has no defect field and the supplied SOP contains no such threshold. Version 2 therefore explicitly requires original-source verification before accepting prior homework claims.

Added rule: 'Verify prior claims against originals. Flag conflicts rather than merging them into a confident answer.' The numerical rules also explicitly block certifying those unsupported figures and transport quotes.

Version 2 is an audit-driven improvement. The actual R1 response later said that 16 historical records “are still In Transit.” This wording could imply current status, which the supplied historical file does not establish. The candidate historical-status rule is recorded in [the change log](instructions/CHANGELOG.md). It has not yet been confirmed installed or retested, and no successful correction is claimed.

## Operation by existing staff

An existing Operations employee uploads updated approved data and asks 'Run the inbound review.' The assistant produces cited exceptions and proposed actions; the employee checks material facts, obtains missing confirmations, and routes decisions through existing roles. The Operations Manager maintains the approved sources and reviews failures when data or rules change. No new role or dedicated AI operator is assumed. R4 and a fresh-chat 'Run the inbound review' check can assess whether special prompting is still required.

## Governance and accountability

Proposed production access is limited to authorized Operations and Procurement staff; Finance receives the cost information needed for approvals. Any broader access requires a business reason and the company's authorization. The Operations Manager is accountable for checking operational recommendations before action, and the designated finance approver remains accountable for spending decisions. These responsibilities do not transfer to the AI. Named thresholds and delegated authorities must be confirmed rather than invented.

The assignment states that Campus ChatGPT Edu content is not used for model training by default. That does not make every output appropriate for every audience. Keep real operating records within the approved workspace, minimize sensitive details, and use only course/demo materials or properly de-identified examples in a public portfolio. A reviewer should check dates, denominators, supplier status, quotes, receiving approvals, and inspection completion before anyone commits funds or releases stock.

## Setup, publication, and reflection

The preparation files are published in this repository. Follow [START_HERE.md](START_HERE.md) to create the ChatGPT project, run tests, and update the final instructions. See [PUBLICATION_CHECKLIST.md](PUBLICATION_CHECKLIST.md) for publication checks and the remaining assignment steps. The real repository link is included in [WRITEUP_DRAFT.md](WRITEUP_DRAFT.md); complete its reflection from actual test observations.

Official references: [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), [GitHub repository quickstart](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories), and [uploading files](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).
