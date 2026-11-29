# Reproduce source calculations; this is not a ChatGPT assistant test.
# Run with Python 3: python3 analysis/verify_data.py
# Standard library only. Inputs are read without modification.
from pathlib import Path
import csv, json, statistics
from datetime import date, timedelta
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
def read_csv(name):
    with (ROOT / 'knowledge' / name).open(newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))

shipments = read_csv('GT_Ops_Inbound_Shipments.csv')
catalog = read_csv('GT_Product_Catalog_Denver.csv')
received = [r for r in shipments if r['Status'] == 'Received']
transit = [r for r in shipments if r['Status'] == 'In transit']
song = [r for r in received if r['Supplier'] == 'Song Hong Apparel']
issues = []
for row in shipments:
    po = row['PO_Number']
    if Decimal(row['Units']) * Decimal(row['Unit_Cost']) != Decimal(row['Line_Cost']):
        issues.append(f'{po}: inconsistent line cost')
    if row['Status'] == 'Received':
        try:
            calculated = (date.fromisoformat(row['Actual_Receipt_Date']) - date.fromisoformat(row['Promised_Date'])).days
            if calculated != int(row['Days_Late']):
                issues.append(f'{po}: inconsistent Days_Late')
        except (ValueError, TypeError):
            issues.append(f'{po}: invalid received-shipment date or Days_Late')
    elif row['Status'] == 'In transit':
        if row['Actual_Receipt_Date'] or row['Days_Late']:
            issues.append(f'{po}: unexpected receipt or delay for in-transit record')
    else:
        issues.append(f'{po}: unknown status')

launch = [r for r in catalog if r['In_Denver_Launch'] == 'Y']
for row in catalog:
    units = Decimal(row['Denver_Opening_Buy_Units'])
    cost, msrp = Decimal(row['Wholesale_Cost']), Decimal(row['MSRP'])
    if units * cost != Decimal(row['Opening_Buy_Cost']):
        issues.append(row['SKU'] + ': inconsistent opening cost')
    if units * msrp != Decimal(row['Opening_Buy_Retail_Value']):
        issues.append(row['SKU'] + ': inconsistent opening retail value')
    if msrp - cost != Decimal(row['Unit_Margin']):
        issues.append(row['SKU'] + ': inconsistent unit margin')
    if abs((msrp - cost) / msrp - Decimal(row['Margin_Pct'])) > Decimal('0.0005'):
        issues.append(row['SKU'] + ': margin percentage outside expected rounding')

def late_count(rows):
    return sum(int(r['Days_Late']) > 0 for r in rows)
def lead(row, key):
    return (date.fromisoformat(row[key]) - date.fromisoformat(row['Order_Date'])).days

suppliers = []
for supplier in sorted(set(r['Supplier'] for r in shipments)):
    all_rows = [r for r in shipments if r['Supplier'] == supplier]
    completed = [r for r in received if r['Supplier'] == supplier]
    late = late_count(completed)
    suppliers.append({'supplier': supplier, 'total': len(all_rows), 'received': len(completed), 'in_transit': len(all_rows)-len(completed), 'late': late, 'late_rate_pct': late / len(completed) * 100, 'mean_days_late': statistics.mean(int(r['Days_Late']) for r in completed)})

targets = {r['SKU']: (date.fromisoformat(r['Order_By_Date']) + timedelta(days=int(r['Lead_Time_Days']))).isoformat() for r in launch}
results = {
    'activity': 'Source data verification; project response tests are tracked separately in tests/ACTUAL_RESPONSES.md',
    'shipment_rows': len(shipments),
    'unique_POs': len(set(r['PO_Number'] for r in shipments)),
    'received': len(received), 'in_transit': len(transit),
    'late_received': late_count(received),
    'network_late_rate_pct': late_count(received) / len(received) * 100,
    'song_received': len(song), 'song_late': late_count(song),
    'song_late_days_sum': sum(int(r['Days_Late']) for r in song),
    'song_average_delay': statistics.mean(int(r['Days_Late']) for r in song),
    'song_delay_range': [min(int(r['Days_Late']) for r in song), max(int(r['Days_Late']) for r in song)],
    'song_planned_lead_times': sorted(set(lead(r, 'Promised_Date') for r in song)),
    'song_actual_lead_days_sum': sum(lead(r, 'Actual_Receipt_Date') for r in song),
    'song_mean_actual_lead_days': statistics.mean(lead(r, 'Actual_Receipt_Date') for r in song),
    'catalog_rows': len(catalog), 'launch_SKUs': len(launch),
    'launch_units': sum(int(r['Denver_Opening_Buy_Units']) for r in launch),
    'launch_merchandise_cost': float(sum(Decimal(r['Opening_Buy_Cost']) for r in launch)),
    'launch_potential_retail_value': float(sum(Decimal(r['Opening_Buy_Retail_Value']) for r in launch)),
    'implied_catalog_targets': targets,
    'denver_PO_in_history': any(r['PO_Number'] == 'SH-2291' for r in shipments),
    'has_defect_field': any('defect' in key.lower() for key in shipments[0]),
    'suppliers': suppliers,
    'row_consistency_issues': issues,
}
assert len(shipments) == 96 and results['unique_POs'] == 96
assert len(catalog) == 8 and len(launch) == 4
assert len(received) == 80 and len(transit) == 16
assert not issues, issues
(ROOT / 'analysis' / 'verification_results.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')

report = '''# Source verification results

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
'''
for row in suppliers:
    report += f"| {row['supplier']} | {row['received']} | {row['late']} | {row['late_rate_pct']:.2f}% | {row['mean_days_late']:.2f} days |\n"
report += '''
## Limits

The CSV has no defect-rate, vessel-booking, freight-quote, current inventory, or Denver receipt fields. The dataset snapshot date is not explicit. A 100% historical rate is a description of 12 completed Song Hong orders, not a guarantee about the next order. A late-rate ranking alone also hides severity: compare average delay and sample size before prioritizing suppliers.

Earlier HW#3 mentions mixed dates, negative/non-numeric delays, and supplier-name variants as cleaning issues. Those conditions were not observed in the supplied table; do not claim that this verification performed those corrections. Historical terms/lead times can differ from catalog values; do not silently overwrite either source to make them match.
'''
(ROOT / 'analysis' / 'verification_results.md').write_text(report, encoding='utf-8')
print(json.dumps(results, indent=2))
