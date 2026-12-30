"""Synthetic worked example. Summarize non-negative measurements; reject the whole file on malformed records."""
import csv, io
from decimal import Decimal, InvalidOperation

def summarize(source, *, strict):
    rows = csv.DictReader(io.StringIO(source))
    if rows.fieldnames != ['sample_id', 'measurement']:
        raise ValueError('invalid header')
    seen = set()
    values = []
    for row in rows:
        try:
            ident = row['sample_id']
            value = Decimal(row['measurement'])
            if not ident or ident in seen or not value.is_finite() or value < 0:
                raise ValueError('invalid record')
            seen.add(ident)
            values.append(value)
        except (TypeError, InvalidOperation, ValueError):
            if strict:
                raise ValueError('invalid record') from None
            # The deliberately inadequate baseline skips malformed records.
    if not values:
        raise ValueError('no measurements')
    return len(values), sum(values)

TESTS = [
    ('valid file', 'sample_id,measurement\nA,4.5\nB,2.5\n', (2,Decimal('7.0'))),
    ('malformed value', 'sample_id,measurement\nA,4.5\nB,broken\n', None),
    ('duplicate ID', 'sample_id,measurement\nA,4.5\nA,2.5\n', None),
    ('empty file', 'sample_id,measurement\n', None),
]

def run(strict):
    print('Corrected candidate' if strict else 'Deliberately inadequate baseline')
    passes = 0
    for name, text, expected in TESTS:
        try:
            result = summarize(text, strict=strict)
        except ValueError:
            result = None
        ok = result == expected
        passes += ok
        print(f'{"PASS" if ok else "FAIL"} | {name} | observed {result!s} | expected {expected!s}')
    print(f'{passes}/{len(TESTS)} assertions passed\n')

if __name__ == '__main__':
    run(False)
    run(True)
