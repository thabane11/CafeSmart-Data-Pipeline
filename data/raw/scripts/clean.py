import csv
from collections import Counter

INPUT = "data/raw/CafeSmart-Report-Messy.csv"
OUTPUT = "data/clean/CafeSmart-Clean.csv"

seen = set()
cleaned = []
log = Counter()

with open(INPUT, newline='', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f, delimiter=';')
    for row in reader:
        ref = row['Reference'].strip()
        if ref in seen:
            log['duplicates_removed'] += 1
            continue
        seen.add(ref)

        cust = row['Customer'].strip().upper()
        if not cust:
            cust = "UNKNOWN"
            log['missing_customer_fixed'] += 1

        status = row['Status'].strip().lower()
        if status == "complete":
            status = "completed"
            log['status_fixed'] += 1

        try:
            amount = float(row['Amount']) if row['Amount'].strip() != "" else 0.0
        except:
            amount = 0.0
        if amount < 0:
            amount = 0.0
            log['negative_amount_fixed'] += 1
        if amount > 1000:
            log['outlier_flagged'] += 1

        start = row['Start'].strip()
        if "-" in start and "/" not in start:
            log['bad_date_skipped'] += 1
            continue
        if "/13/" in start:
            log['bad_date_skipped'] += 1
            continue

        cleaned.append({
            'Type': row['Type'].strip(),
            'Reference': ref,
            'Customer': cust,
            'Computer': row['Computer'].strip(),
            'Start': start,
            'End': row['End'].strip(),
            'Status': status,
            'Amount': amount
        })

print(f"Done! Cleaned {len(cleaned)} rows")
print(log)
