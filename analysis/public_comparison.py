"""Optional. Run with the path to UCI's original ZIP. Requires xlrd >=2,<3."""
import argparse
import csv
from pathlib import Path
from zipfile import ZipFile

import xlrd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    with ZipFile(args.archive) as zipped:
        workbook = xlrd.open_workbook(file_contents=zipped.read('default of credit card clients.xls'))
    sheet = workbook.sheet_by_index(0)
    headers = sheet.row_values(1)
    delay = headers.index('PAY_0')
    target = headers.index('default payment next month')
    groups = {'Below 2': [0, 0], '2 or more': [0, 0]}
    for row in range(2, sheet.nrows):
        status, outcome = sheet.cell_value(row, delay), sheet.cell_value(row, target)
        if outcome not in (0, 1):
            raise ValueError(f'Invalid default indicator at row {row + 1}')
        counts = groups['2 or more' if status >= 2 else 'Below 2']
        counts[0] += 1
        counts[1] += int(outcome)
    groups['All clients'] = [sum(counts[i] for counts in groups.values()) for i in (0, 1)]
    output = Path(__file__).resolve().parents[1] / 'results' / 'public_comparison.csv'
    with output.open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['september_repayment_status_code', 'clients', 'next_month_defaults', 'default_pct'])
        for label, (n, defaults) in groups.items():
            writer.writerow([label, n, defaults, round(100 * defaults / n, 2)])


if __name__ == '__main__':
    main()
