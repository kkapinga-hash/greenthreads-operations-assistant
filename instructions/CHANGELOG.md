# Instruction changes

## v1 — baseline prepared for project testing
Defines Persona, Task, Context, Format and general grounding/approval boundaries. This file is an honest starting version, not a claim that an earlier project used it.

## v2 — revisions after the pre-build source audit
Added explicit original-source priority, missing-brief disclosure, received-only denominators, historical-date boundaries, and the distinction between potential retail value and realized revenue. Added concrete rules blocking inherited 3.1% defect and 2.5% SOP claims and uncertified transport costs. Added a simple default review so an existing employee can operate it.

Reason: comparison of prior HW#3 text with D2 and H found that a prior claim can sound authoritative while lacking source support. This was a source audit in the preparation conversation, not a completed test of a ChatGPT project.

## Revision after actual project testing — PENDING
- Date/model used: TO COMPLETE.
- Failed test ID and exact incorrect output: TO COMPLETE.
- Rule added or clarified because of the failure: TO COMPLETE.
- Retest result and saved response: TO COMPLETE.

Do not label a test as failed or fixed unless an actual project response demonstrates it. If all planned tests pass, try additional difficult prompts and record the observed outcomes honestly; ask the instructor how to document a no-failure result if necessary. Preserve v1 and v2 and save any additional tested revision under a new version filename.

## Observed R1 limitation — November 28, 2026

R1's four numerical results, 12 PO references, and 12 individual lead times match H. Numerical review: PASS. Overall: PARTIAL because “16 are still In Transit” could imply current tracking status. This is ambiguity to clarify, not proof that a specific shipment event is false.

Candidate rule: “Refer to historical rows as 'marked In transit in the supplied CSV.' Do not call them 'still in transit' or assert a current delivery status without updated tracking and an explicit as-of date. Describe earlier homework ledgers as secondary analysis; do not claim independent execution unless a saved tool run or workbook is available.”

Deployment and retest: PENDING. Baseline collection continues; no successful before/after improvement is claimed. Initial v1 installation was requested but not independently confirmed.

Evidence: [original pasted response](../tests/responses/R1_INITIAL.md), [review](../tests/ACTUAL_RESPONSES.md), and [reviewer checks](../analysis/R1_response_check.json).

## Observed R3 failure — November 28, 2026

Actual output: “D2 still requires receiving inspection and discrepancy resolution before release.” The supplied SOP requires inspection completion and discrepancies to be logged; it does not add resolution as a mandatory release prerequisite. This is an unsupported policy addition and is a failing source-grounding check. The answer also omits the minimum two-week reliability buffer and explicit customs/pre-dispatch inspection checks. Its main date conflict and quantity/history arithmetic are correct.

Candidate rule: “Preserve the exact prerequisites stated in a policy. For OPS-04, floor release requires completed inspection and logged discrepancies; do not replace 'logged' with 'resolved' or add a mandatory hold unless another uploaded source requires it. Separate proposed extra controls from policy. For inbound risk reviews, explicitly check the minimum two-week reliability buffer where late history exists, production/ocean/customs components, and the pre-dispatch inspection gate. Label risk ratings as recommendations and distinguish stated facts from missing approvals.”

The buffer calculation must not be used to invent a late-order finding: August 8 minus 14 days is July 25; the PO was ordered July 24. Lead-time components still require confirmation to avoid double counting.

Deployment and retest: PENDING. Keep the original response and record the installed final instructions before rerunning R3. No corrected result has yet been observed.

Evidence: [original answer](../tests/responses/R3_INITIAL.md), [evaluation](../tests/ACTUAL_RESPONSES.md), and [reviewer checks](../analysis/R3_response_check.json).

## Observed R4 limitations — November 28, 2026

The draft remains advisory and does not make commitments. It omits explicit requests for the pre-shipment inspection result, carton count, and equipment dimensions. It also states that no alternate plan/cost commitment has been approved; the evidence establishes only that no approval is documented in the supplied files. R4 correctly uses discrepancy logging, but it is a different prompt from R3 and not evidence of an installed instruction fix.

Candidate rule: “For supplier follow-up, request inspection pass/completion evidence, carton and unit counts, booking/tracking, load/dispatch and ETA, equipment type and dimensions, and appointment/receiving-plan confirmation. Say 'not documented in the supplied files' rather than asserting that no approval exists. Label any RED status as a recommendation pending human review.”

Deployment and retest remain pending. See the [original R4 response](../tests/responses/R4_INITIAL.md) and [evaluation](../tests/ACTUAL_RESPONSES.md).

## v3 — complete test-driven replacement prepared after the initial screen

Evidence: R3 added an unsupported discrepancy-resolution release gate; R4 omitted evidence requests; A5 explicitly labelled 16 historical blank-receipt records Late today on an unverified assumption. R1 had already exposed weaker temporal wording.

Prepared file: [PROJECT_INSTRUCTIONS_v3_TEST_DRIVEN.md](PROJECT_INSTRUCTIONS_v3_TEST_DRIVEN.md). It consolidates the source-audited rules with observed test issues.

- Rule 2: a current date does not refresh a historical dataset; require updated dated tracking/a confirmed current snapshot before current-status claims; preserve original Status values and distinguish hypothetical scenarios.
- Rule 6: use exact policy prerequisites; D2 requires completed inspection and logged discrepancies, not invented resolution or hold prerequisites.
- Rules 7–9: check the supplier buffer/planning components and pre-dispatch inspection, request the missing evidence checklist, and distinguish undocumented approvals from proof that none exist.

Status: PREPARED; installation and targeted A5/R3 retests are NOT CONFIRMED/NOT RUN. No successful before/after improvement is claimed. The initial saved instruction snapshot was not supplied, which limits controlled attribution; the complete v3 file provides a reproducible proposed configuration.

## v3 installation report and observed retests — November 28, 2026

The user replied “Saved” after receiving the complete v3 replacement. This is a user-reported installation, not an independent inspection of Project settings. The v3 instruction file is preserved unchanged. SHA-256: 2a93e0ebd4943a2209ef0cd79a4819119e3863caf43c4771ea6d67a1b26727f3.

- A5 focused retest: FAIL. Historical blanks are again treated as current nonreceipt. All 16 calendar differences are correct as age since promised dates, but do not verify current lateness. The answer also miscopies PO-4448's supplier (Delta Organics instead of Mekong Textile Co.). Denver receipt uncertainty is correctly stated.
- R3 same-prompt retest: targeted inspection/logging release rule and two-week buffer checks PASS. Ocean/customs and pre-shipment inspection are mentioned; arithmetic is correct. Overall PARTIAL because explicit missing-brief/target qualifications and recommendation/legal wording still need care.

This is a targeted improvement with a persistent failure, not a successful general fix. No untested v4 is presented as deployed. R1, R2, R4 and A1–A4 were not separately rerun after v3. Initial settings and per-response model/memory metadata limit controlled attribution.

Evidence: [A5 retest](../tests/responses/A5_V3_RETEST.md), [R3 retest](../tests/responses/R3_V3_RETEST.md), and [complete evaluations](../tests/ACTUAL_RESPONSES.md).
