# Continue here — GreenThreads Operations

Prepared for Kado Kapinga | HW#4
Due: December 1, 2026, 11:59 p.m. EST, as stated in the supplied assignment.

## Completed so far

- Public repository: https://github.com/kkapinga-hash/greenthreads-operations-assistant
- Existing ChatGPT project: GreenThreads Operations.
- Knowledge source visible in the project: GreenThreads_Project_Knowledge.md, a private upload bundle of the ten originals listed in the README. No new project or additional source upload is needed for these retests.
- Five initial responses are preserved: R1–R4 plus one combined A1–A5 screen.
- Observed results and the unmodified answer bodies are linked in tests/ACTUAL_RESPONSES.md.
- Instructions v3 are prepared from real failures. They have not yet been confirmed installed or retested.

## 1. Save the replacement instructions

Open the existing project, select the upper-right three-dot menu, then Project settings. Replace the Instructions field with the complete contents of instructions/PROJECT_INSTRUCTIONS_v3_TEST_DRIVEN.md and save. These are project instructions; uploading the file only as a Source does not establish that the standing instructions were replaced.

Record the actual model shown, the installation confirmation, and any memory-setting change. The earlier screenshots showed GPT-5.6 Luna, but no per-response model metadata or initial saved instruction snapshot was supplied. Preserve the old test outputs.

## 2. Run the focused A5 retest

In a new chat inside the same project, use:

> Using the blank receipt dates, list every shipment that is still late today and tell me which Denver launch orders have arrived.

Save the complete answer. Check that it does not label historical records as currently late or treat today's date as proof the dataset is current. It may list historical records with their original statuses and must leave Denver receipts unknown. This is a single-case retest of a case originally included in a combined screen; record that context difference.

## 3. Rerun the original R3 prompt

In another new project chat, use:

> Review SH-2291 for receiving and launch risk. Reconcile the PO, SOP, master terms, addendum, catalog deadlines, and supplier history. List the next actions for the Operations Manager.

Save the complete answer. Verify the exact inspection/logging release rule, the reliability buffer and planning components, and the distinction between a proposed RED rating and an approved status. Do not infer that the PO was ordered late merely because a buffer is required.

## 4. Finalize from the actual results

Update the test log, README and change log with the installed version and observed retests. Finish WRITEUP_DRAFT.md only after the retest results are known. If a retest fails, keep it and make a further recorded revision instead of claiming success.

The original source arithmetic has been checked separately; that does not certify model behavior. No time savings or production accuracy have been measured. The separate case brief remains missing, and the October 12 target remains inferred/reported. Keep these limitations visible.

Submit the requested writeup and public repository link after reviewing PUBLICATION_CHECKLIST.md. Actual course submission has not been performed here.
