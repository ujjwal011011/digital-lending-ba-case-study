"""Run from any directory with Python 3.8+ and SQLite 3.25+."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_input(name):
    with (ROOT / 'data' / (name + '.csv')).open(newline='', encoding='utf-8') as source:
        return list(csv.DictReader(source))


def write_result(name, columns, rows):
    path = ROOT / 'results' / (name + '.csv')
    with path.open('w', newline='', encoding='utf-8') as target:
        writer = csv.writer(target, lineterminator='\n')
        writer.writerow(columns)
        writer.writerows(rows)


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f'{label}: got {actual}, expected {expected}')
    print(f'PASS {label}: {actual}')


def main():
    db = sqlite3.connect(':memory:')
    schema = {
        'stages': 'step INTEGER PRIMARY KEY, stage TEXT UNIQUE, entrants INTEGER NOT NULL CHECK(entrants > 0)',
        'outcomes': 'population TEXT, outcome TEXT, cases INTEGER CHECK(cases >= 0), PRIMARY KEY(population, outcome)',
        'segments': 'segment TEXT PRIMARY KEY, loans INTEGER CHECK(loans > 0), dpd60 INTEGER CHECK(dpd60 BETWEEN 0 AND loans)'
    }
    for table, columns in schema.items():
        rows = read_input(table)
        db.execute(f'CREATE TABLE {table} ({columns})')
        parameters = ', '.join(':' + key for key in rows[0])
        db.executemany(f'INSERT INTO {table} VALUES ({parameters})', rows)
    db.executescript((ROOT / 'analysis' / 'metrics.sql').read_text())
    counts = dict(db.execute('SELECT stage, entrants FROM stages'))
    applied, funded = counts['Personal details'], counts['Disbursed']
    check('stage losses', db.execute('SELECT SUM(lost) FROM funnel').fetchone()[0], applied - funded)
    check('increasing stage counts', db.execute('SELECT COUNT(*) FROM funnel WHERE lost < 0').fetchone()[0], 0)
    totals = dict(db.execute('SELECT population, SUM(cases) FROM outcomes GROUP BY population'))
    uw = dict(db.execute("SELECT outcome, cases FROM outcomes WHERE population = 'Underwriting'"))
    check('KYC losses', totals['KYC non-progression'], counts['KYC'] - counts['Underwriting'])
    check('underwriting population', totals['Underwriting'], counts['Underwriting'])
    check('approvals', uw['Approved'], counts['Offer screen'])
    check('seven-day no-decision detail', totals['No decision'], uw['No decision at seven days'])
    check('primary rejection reasons', totals['Policy rejection'], uw['Policy rejection'])
    check('segment disbursals', db.execute('SELECT SUM(loans) FROM segments').fetchone()[0], funded)
    check('60+ DPD cases', db.execute('SELECT SUM(dpd60) FROM segments').fetchone()[0], 1323)
    for view, order in [('funnel', 'step'), ('outcome_mix', 'population, cases DESC'), ('segment_risk', 'loans')]:
        result = db.execute(f'SELECT * FROM {view} ORDER BY {order}')
        write_result(view, [item[0] for item in result.description], result)
    stuck = db.execute("SELECT cases FROM outcomes WHERE outcome = 'Scored with no outcome'").fetchone()[0]
    scenarios = []
    # Whole extra loans; keep expected default counts fractional for the sensitivity calculation.
    for entry in read_input('scenarios'):
        extra = round(stuck * float(entry['resolved_share']) * float(entry['approval_share']) * float(entry['funding_share']))
        for baseline in [0.046, 0.040]:
            risk = (funded * baseline + extra * float(entry['added_loan_dpd90'])) / (funded + extra)
            scenarios.append([entry['scenario'], baseline, extra, round(100 * (funded + extra) / applied, 3),
                              round(100 * risk, 3), 'Above ceiling' if risk > 0.043 else 'Within ceiling'])
    write_result('sensitivity', ['scenario', 'base_90plus_fraction', 'extra_loans', 'conversion_pct',
                                 'blended_90plus_pct', 'ceiling_status'], scenarios)


if __name__ == '__main__':
    main()
