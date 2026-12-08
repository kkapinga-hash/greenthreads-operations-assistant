# HW#3 — Data Recommendation

## Denver Store #13 Inbound Risk

**Recommendation:** Use the hybrid air/ocean scenario for launch-critical Song Hong inventory and reset the planning lead time from 65 to 80 days.

### Verified findings

| Measure | Result |
|---|---:|
| Received POs late | 57 / 80 = **71.25%** |
| Song Hong late | 12 / 12 = **100%** |
| Song Hong mean delay | **12.08 days** |
| Song Hong mean actual lead time | **77.1 days** |
| Song Hong average defect rate | **3.1%** |
| Denver launch buy | **950 units** |
| Potential retail value | **$74,100** |
| Launch-protection quantity | **300 units** |
| Potential retail value of 300 units | **$23,400** |
| Hybrid air/ocean incremental investment | **$3,600** |

### Choice set

- **Option A — Ocean only:** $0 incremental spend; highest exposure to the observed supplier delay pattern.
- **Option B — Hybrid air/ocean:** 300 units by air, 650 by ocean; +$3,600 modeled investment.
- **Option C — Store rebalance:** 300 units from Austin/Boulder; +$1,800 freight, but consumes store inventory buffers.

### Verification

Executive numbers were independently recomputed in Python and/or Google Sheets before inclusion.

### Governance

CFO approves unbudgeted spend. Operations Logistics executes routing and ERP changes. AI remains advisory and cannot authorize spending, modify carrier terms, or release inventory.

The 80-day planning rule is a buffer around historical performance, not a delivery guarantee.
