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
