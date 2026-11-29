# Source register and corrections

Prepared November 28, 2026 for Kado Kapinga. This is a classroom case, not a live shipment tracking system.

## Original materials available

| ID | File | Provenance and use |
| --- | --- | --- |
| D1 | D1_PO_SH-2291.txt | User-supplied PO confirmation; transcribed from pasted text, with paragraph wrapping normalized. |
| D2 | D2_OPS-04_Receiving_SOP.txt | User-supplied SOP v2.1; transcribed from pasted text, with paragraph wrapping normalized. |
| D3 | D3_Song_Hong_Master_Terms.txt | User-supplied selected contract terms; transcribed from pasted text, with paragraph wrapping normalized. |
| D4 | D4_Denver_Receiving_Addendum.txt | User-supplied site rules; transcribed from pasted text, with paragraph wrapping normalized. |
| H | GT_Ops_Inbound_Shipments.csv | User-pasted table converted to CSV; 96 rows and 14 columns. Original row order and blank values retained. Historical orders to other stores; Denver PO SH-2291 is absent. |
| C | GT_Product_Catalog_Denver.csv | User-pasted table converted to CSV; eight rows and 21 columns, including four Denver launch products. |

## Prior homework included for continuity

The three DOCX files in prior_homework are earlier student work. They establish the Operations function, use cases, synthesis, and prior findings. They are secondary analysis and must be checked against D1–D4, H, and C; they are not independent proof of their own numerical claims.

- GreenThreads_Operations_AI_Opportunity_Brief.docx: HW#1; supplier follow-up, inbound exceptions, inventory risk, and operations reporting.
- Kado_Kapinga_HW2_Operations_Synthesis_Brief_Final.docx: HW#2; cross-document receiving and delivery conflicts.
- HW3_Executive_Data_Recommendation_Denver_Store_13_Kado_Kapinga.docx: HW#3; shipment history and proposed transport/planning choices.

## Missing material and confirmed limitations

The separate case brief is unavailable. Do not invent or claim to have uploaded it. The four launch order-by dates plus their catalog lead times all imply October 12, 2026 as a common planning target; prior homework also reports that opening date. This is an inferred/reported target, not independent verification from an available case brief. D4 directly establishes receiving availability from October 13. A project can be built with these sources, but the missing brief remains an assignment limitation.

The historical dataset has no explicit snapshot date. Its historical In transit rows are not evidence of their current status. The catalog's Days_Until_Order_Deadline is also a historical field, not today's countdown.

## Corrections from the pre-build source audit

| Earlier assertion | Source-grounded treatment |
| --- | --- |
| Song Hong defect rate is 3.1%. | H has no defect field. This appears in HW#3 only and cannot be verified from the supplied original sources. Do not report it as verified. |
| OPS-04 has a 2.5% defect/quarantine threshold. | D2 contains no such numerical threshold. Cite the actual count, inspection, logging, and release rules instead. |
| Air freight costs $3,600; transfer costs $1,800. | These are earlier scenario figures. Original freight rates, handling quotes, stock availability, and scenario evidence are not available. Do not present them as verified quotes or approved plans. |
| Song Hong has a contractual 65-day lead time. | C lists 65 days; D3 does not establish that number as a contractual term. The 12 received Song Hong orders each have 65 days from order to promised date. |
| An 80-day lead time has been adopted. | HW#3 proposes 80 days. No approval or ERP change is supplied. Treat this as a recommendation, not company policy or a guarantee. |
| Give 72 hours' pre-arrival notice as an SOP requirement. | HW#2 proposes this control. It is not a requirement stated in D2. |
| 931 units are guaranteed usable inventory. | 931 is the lower bound of the contractual quantity tolerance for 950 units. It does not guarantee accepted, undamaged, inspected, sale-ready inventory. |
| The earlier report verified every claim with Python/Sheets. | The prior report says this, but no underlying workbook was supplied. Only calculations actually reproduced in analysis/verification_results.md have been checked in this build. |

Do not silently rewrite original source data or earlier homework. Keep the evidence trail and explain a discrepancy when it affects the answer. Treat this correction note as a guide to locating evidence; verify a claim in the underlying original file.
