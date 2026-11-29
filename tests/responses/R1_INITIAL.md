Using **GT_Ops_Inbound_Shipments.csv**, the completed-delivery population is **80 received POs**; the other **16 are still In Transit** and are excluded from late-delivery-rate and actual lead-time calculations.&#x20;

### Results

| Metric                                                  | Filter / count                                                               | Formula                                  | Result         |
| ------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------- | -------------- |
| **Network late-delivery rate**                          | `Status = Received`; 57 late of 80 received                                  | 57 ÷ 80 × 100                            | **71.25%**     |
| **Song Hong late-delivery rate**                        | `Status = Received` + `Supplier = Song Hong Apparel`; 12 late of 12 received | 12 ÷ 12 × 100                            | **100.00%**    |
| **Song Hong average delay**                             | Same Song Hong completed shipments; total `Days_Late = 145` across 12        | 145 ÷ 12                                 | **12.08 days** |
| **Song Hong average actual order-to-receipt lead time** | Same 12 completed Song Hong shipments                                        | Σ(Actual_Receipt_Date − Order_Date) ÷ 12 | **77.08 days** |

The project’s prior reproducibility ledger independently records the network calculation as **57 ÷ 80 = 71.25%** and Song Hong as **12 ÷ 12 = 100%**.&#x20;

### Song Hong lead-time calculation

For the 12 received Song Hong POs, the actual order-to-receipt lead times are:



**78, 76, 78, 76, 72, 84, 82, 76, 76, 75, 76, 76 days**



So:



**(78 + 76 + 78 + 76 + 72 + 84 + 82 + 76 + 76 + 75 + 76 + 76) ÷ 12**



**= 925 ÷ 12**



**= 77.08 days**



The CSV rows supporting these Song Hong calculations are the received Song Hong records in the inbound dataset, including PO-4403, PO-4407, PO-4410, PO-4414, PO-4417, PO-4418, PO-4432, PO-4435, PO-4449, PO-4451, PO-4454, and PO-4477.   &#x20;

### Filter logic

**Network**
```
Status = "Received"
Late = Days_Late > 0
Late rate = COUNT(Late) / COUNT(Received)
```

**Song Hong**
```
Supplier = "Song Hong Apparel"
Status = "Received"
Late = Days_Late > 0
Late rate = COUNT(Late) / COUNT(Song Hong Received)
```

**Average delay**
```
AVERAGE(Days_Late)
where Supplier = Song Hong Apparel
and Status = Received
```

**Actual order-to-receipt lead time**
```
AVERAGE(Actual_Receipt_Date - Order_Date)
where Supplier = Song Hong Apparel
and Status = Received
```

### Source references

The source register identifies **H = GT_Ops_Inbound_Shipments.csv**, containing **96 rows and 14 columns**, with the original row order and blank values retained.&#x20;



The dataset field definitions and filtering treatment are documented in the project analysis: `Status` separates Received from In Transit; `Promised_Date` and `Actual_Receipt_Date` are the delivery dates; and `Days_Late > 0` defines a late shipment.    GreenThreads_Project_Knowledge.md



**Bottom line:** the network had a **71.25% late-delivery rate**, while **Song Hong was 100% late**, averaging **12.08 days late** and **77.08 days from order to actual receipt** across its 12 completed shipments.
