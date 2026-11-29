# Source verification results

These calculations were executed with the included Python script. They check the transcribed case data; they are not results from a custom ChatGPT project. No source rows were removed or rewritten.

## Checks completed

- 96 rows, 96 unique PO numbers; 80 Received and 16 In transit.
- All 80 recorded Days_Late values agree with receipt date minus promised date.
- All 96 shipment line costs agree with units times unit cost.
- In-transit records have blank receipt dates and blank Days_Late; blanks remain blank.
- Eight catalog products; four marked for Denver launch. Opening costs, retail values, and unit margins reconcile. Margin_Pct is consistent within displayed rounding.
- No row-consistency errors detected in these checks. This does not independently verify the truth of the source data.

## Reproduced findings

| Measure | Formula/scope | Result |
| --- | --- | --- |
| Network late rate | Received only; Days_Late > 0; 57 / 80 | 71.25% |
| Song Hong late rate | Supplier = Song Hong Apparel; Received only; 12 / 12 | 100% |
| Song Hong average delay | Sum Days_Late / received count; 145 / 12 | 12.08 days |
| Song Hong delay range | Min/max Days_Late for those 12 rows | 7–19 days |
| Song Hong planned order-to-promise lead time | Promised_Date minus Order_Date | 65 days for each received Song Hong row |
| Song Hong actual mean lead time | Sum(receipt minus order date) / 12; 925 / 12 | 77.08 days |
| Denver opening units | Sum launch Y rows | 4,600 units |
| Denver merchandise cost | Sum launch Y Opening_Buy_Cost | $110,000 |
| Denver potential retail value | Sum launch Y Opening_Buy_Retail_Value | $287,800 |
| Bamboo Joggers retail value | 950 × $78 | $74,100 |
| Contractual jogger quantity interval | 950 × (1 ± 0.02) | 931–969 units; not a guarantee of usable stock |
| Catalog planning target | Each launch Order_By_Date + Lead_Time_Days | October 12, 2026; inferred, not confirmed by an available brief |
| Minimum buffer adjustment illustration | August 8 minus 14 calendar days | July 25, 2026; other required allowances still need review |

## Supplier comparison

| Supplier | Received | Late | Late rate | Average delay, all received |
| --- | ---: | ---: | ---: | ---: |
| Andes Knitworks | 23 | 12 | 52.17% | 0.52 days |
| Delta Organics | 28 | 16 | 57.14% | 0.75 days |
| Mekong Textile Co. | 17 | 17 | 100.00% | 6.94 days |
| Song Hong Apparel | 12 | 12 | 100.00% | 12.08 days |

## Limits

The CSV has no defect-rate, vessel-booking, freight-quote, current inventory, or Denver receipt fields. The dataset snapshot date is not explicit. A 100% historical rate is a description of 12 completed Song Hong orders, not a guarantee about the next order. A late-rate ranking alone also hides severity: compare average delay and sample size before prioritizing suppliers.

Earlier HW#3 mentions mixed dates, negative/non-numeric delays, and supplier-name variants as cleaning issues. Those conditions were not observed in the supplied table; do not claim that this verification performed those corrections. Historical terms/lead times can differ from catalog values; do not silently overwrite either source to make them match.
