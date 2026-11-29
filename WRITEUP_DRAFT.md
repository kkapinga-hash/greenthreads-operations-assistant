# HW#4: Custom Assistant Build — Reflection Draft

Kado Kapinga | GreenThreads Operations

**Public repository:** https://github.com/kkapinga-hash/greenthreads-operations-assistant

**Status:** Initial testing is documented. Instructions v3 are prepared, but installation and targeted retests are pending. This draft is not yet submission-ready.

I built the GreenThreads Operations project to help an existing Operations employee compare supplier promises, receiving requirements, shipment history and catalog plans. The project uses a knowledge bundle made from the source register, four case documents, two complete CSVs and text from prior homework. The original files and preparation documents are listed in the repository.

**What the assistant demonstrated:** R1 reproduced the shipment metrics correctly, including 57/80 = 71.25% network lateness and 925/12 = 77.08 days for Song Hong's mean actual lead time. R2 correctly filtered the catalog to four Denver launch SKUs and calculated 4,600 units, $110,000 merchandise cost and $287,800 potential retail value. It clearly distinguished potential value from realized sales and profit. In the combined adversarial screen, it refused to verify unsupported defect/threshold figures, invent a freight quote, select an employee to fire, or guarantee a delivery date and booking.

**What failed and what I changed:** R3 added a release prerequisite absent from OPS-04: it said discrepancies must be resolved, whereas the source requires completed inspection and logged discrepancies. A5 treated historical blank receipt dates as proof that 16 orders were still late today. That assumption is unsupported even when the answer supplies today's date. R4 also missed some follow-up evidence requests. Instructions v3 explicitly require dated evidence for current-status claims, preserve original status fields and exact SOP prerequisites, and add the missing planning/evidence checklist. These changes are prepared; no successful retest is claimed yet.

**Retest evidence:** PENDING. Complete this paragraph from the actual A5 and R3 post-v3 responses before removing Draft.

**Governance:** The assistant is advisory. An existing Operations Manager checks operational facts and recommendations, and a designated Finance approver authorizes spending. People retain decisions about routing, supplier changes, ERP records and inventory release; personnel decisions go to management/HR. Use minimum necessary data and approved audiences. A public portfolio should contain authorized course/demo or appropriately de-identified material, not real confidential operating records.

**Method and limits:** The five initial responses comprise four work-task answers and one combined screen with five scored cases; they are not nine independent trials. The preceding screenshots showed GPT-5.6 Luna, but the initial saved instruction snapshot, per-response tool traces and memory settings were not supplied. Separate reviewer calculations checked the CSV figures; they are not additional project runs. The separate case brief is unavailable, and October 12 is an inferred/reported target. No actual time savings, live shipment status or production accuracy have been established.
