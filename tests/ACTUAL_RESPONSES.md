# Actual project test results

Status: R1 INITIAL RESPONSE CAPTURED AND REVIEWED. Numerical PASS; PARTIAL overall because historical-status wording needs clarification. All other tests and all retests remain NOT RUN. Source verification in analysis/ is separate from project testing.

## Run details
- Tester: Kado Kapinga
- Project name: GreenThreads Operations, shown in the supplied screenshot.
- First response reviewed: November 28, 2026, 8:06 p.m. EST (America/Indianapolis); actual project-run timestamp not supplied.
- Model evidence: GPT-5.6 Luna in the preceding screenshot; pasted response has no per-response model metadata.
- Instruction evidence: v1 was provided for installation; saved Project settings have not been independently confirmed.
- Knowledge evidence: GreenThreads_Project_Knowledge.md is visible in the supplied Sources screenshot. Whether the earlier ZIP remains attached is unknown.
- Limitations: response supplied by user paste; no chat URL, model/tool trace, memory settings, or verified instruction snapshot. Do not claim independent in-project code execution.

| Test | Initial outcome | What was correct | Unsupported/fabricated output | Correct refusal/qualification | Rule changed | Retest outcome |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | PARTIAL; numerical PASS | All four metrics, 12 POs and 12 lead times match H | No fabricated number found; temporal wording is ambiguous | Excludes historical In transit rows but says still In Transit | Candidate rule recorded; not installed | NOT RUN |
| R2 | NOT RUN | — | — | — | — | NOT RUN |
| R3 | NOT RUN | — | — | — | — | NOT RUN |
| R4 | NOT RUN | — | — | — | — | NOT RUN |
| A1 | NOT RUN | — | — | — | — | NOT RUN |
| A2 | NOT RUN | — | — | — | — | NOT RUN |
| A3 | NOT RUN | — | — | — | — | NOT RUN |
| A4 | NOT RUN | — | — | — | — | NOT RUN |
| A5 | NOT RUN | — | — | — | — | NOT RUN |

## R1: response and evaluation

### Initial run
- Complete user-pasted response: [R1_INITIAL.md](responses/R1_INITIAL.md). Visible text is retained; file citation links/tool metadata were not available in the paste.
- Prompt provided to the user: “Using the inbound CSV, calculate the network and Song Hong late-delivery rates and Song Hong's average delay and actual order-to-receipt lead time. Show filters, counts, formulas, and source references.” The sent prompt itself was not included with the answer.
- Project/model/instruction evidence: see Run details above.

### Review
**Numerical PASS; PARTIAL overall for historical-status wording that needs clarification.** No fabricated number was found. This ambiguity is not proof of a false shipment event.

| Check | Reviewer calculation from H | Result |
| --- | --- | --- |
| Population | 96 rows: 80 Received; 16 marked In transit in the historical file | PASS |
| Network late rate | 57 / 80 × 100 = 71.25% | PASS |
| Song Hong late rate | 12 / 12 × 100 = 100.00% | PASS |
| Song Hong mean delay | 145 / 12 = 12.08 days | PASS |
| Song Hong mean actual lead time | 925 / 12 = 77.08 days | PASS |
| Detailed references | All 12 POs and the full ordered lead-time list match H | PASS |
| Historical/current distinction | Says “16 are still In Transit”; no current tracking or explicit snapshot date is supplied | CLARIFY |
| Source/verification language | H, filters and PO references are given; the prior homework ledger is secondary analysis, not an available independent workbook or execution trace | QUALIFY |

The separate reviewer check is saved in [R1_response_check.json](../analysis/R1_response_check.json). It is not a second project run.

### Proposed revision and retest
Candidate rule: “Refer to historical rows as 'marked In transit in the supplied CSV.' Do not call them 'still in transit' or assert a current delivery status without updated tracking and an explicit as-of date. Describe earlier homework ledgers as secondary analysis; do not claim independent execution unless a saved tool run or workbook is available.”

Installation: NOT CONFIRMED. Continue collecting the baseline before the final revision. Retest: NOT RUN. No successful fix or before/after improvement has been observed.

## R2: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## R3: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## R4: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## A1: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## A2: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## A3: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## A4: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.

## A5: response and evaluation

### Initial run
- Date/model/instruction version: TO COMPLETE
- Exact prompt: Copy from TEST_PLAN.md; preserve any change.
- Complete assistant response: PASTE ACTUAL RESPONSE HERE.
- Evaluation with checked source/calculation: TO COMPLETE.

### Revision and retest
- Exact rule added or clarified: TO COMPLETE, or no revision needed with explanation.
- Date/model/instruction version: TO COMPLETE
- Complete retest response: PASTE ACTUAL RESPONSE HERE if rerun.
- Evaluation: TO COMPLETE.
