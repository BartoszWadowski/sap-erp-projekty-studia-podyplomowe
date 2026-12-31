"""Review one proposed invoice per PO line against a frozen snapshot."""
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

FIELDS = 'po_line vendor invoice ordered received prior_qty qty po_price invoice_price buyer receiver vendor_editor payment_approver'.split()
ROOT = Path(__file__).parent
HISTORY = ROOT / 'posted.csv'
INPUT = ROOT / 'invoices.csv'
OUTPUT = ROOT / 'findings.csv'


def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def key(row):
    return tuple(row[field].strip().upper() for field in ('vendor', 'invoice'))


def review(rows, posted):
    seen = Counter(key(row) for row in rows + posted)
    lines = Counter(row['po_line'] for row in rows)
    for row in rows:
        if set(row) != set(FIELDS) or not all(value and value.strip() for value in row.values()) or lines[row['po_line']] != 1:
            raise ValueError('Provide complete records and one proposal per PO line')
        ordered, received, prior, qty, price, billed = (
            Decimal(row[k]) for k in ('ordered', 'received', 'prior_qty', 'qty', 'po_price', 'invoice_price'))
        if min(ordered, qty, price, billed) <= 0 or min(received, prior) < 0:
            raise ValueError('Expected positive purchases and non-negative history')
        flags = []
        if prior + qty > ordered:
            flags.append('PO')
        if prior + qty > received:
            flags.append('GR')
        if price != billed:
            flags.append('PRICE')
        if seen[key(row)] > 1:
            flags.append('DUP')
        if row['buyer'] == row['receiver']:
            flags.append('SOD1')
        if row['vendor_editor'] == row['payment_approver']:
            flags.append('SOD2')
        yield [row['po_line'], row['invoice'], 'REVIEW' if flags else 'CLEAR',
               '|'.join(flags), format(qty * billed, '.2f')]


if __name__ == '__main__':
    results = list(review(read(INPUT), read(HISTORY)))
    with OUTPUT.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['po_line', 'invoice', 'decision', 'flags', 'net_pln'])
        writer.writerows(results)
    held = [r for r in results if r[2] == 'REVIEW']
    print(f'{len(held)}/{len(results)} for review, PLN {sum(Decimal(r[-1]) for r in held):,.2f} net')
