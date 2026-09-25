"""Ninth disjoint historical source-role frame; no automatic adjudication."""
import argparse
import json

import theory263_bulk_selection as reader
from theory257_adjudication import ROOT, file_sha, install, json_data

BASELINE = '7f8af1f48d5d5d54c1e6497b3935e9834229eb29'
OLD = 'adjudication/theory265/operational-records-v1.jsonl.gz'
PRIOR = 'adjudication/theory265/coverage-v1.json'


def exclusion():
    coverage = reader.read_json(PRIOR)
    assert coverage['historical_population'] == 279845
    assert coverage['combined_reviewed'] == 223920
    assert coverage['combined_registry']['path'] == OLD
    assert file_sha(ROOT / OLD) == coverage['combined_registry']['sha256']
    rows = reader.read_gzip(OLD)
    ids = {(r['collection'], r['id']) for r in rows}
    assert len(ids) == len(rows) == len({r['id'] for r in rows}) == 223920
    return ids, {p: file_sha(ROOT / p) for p in (OLD, PRIOR)}


def current_install(path, data):
    if path == reader.MANIFEST:
        d = json.loads(data)
        d.pop('exclusion_equals_five_prior_selections_plus_targeted24', None)
        d.update(schema='Theory266NinthDisjointFrame-v1',
                 exclusion_definition='exact Theory265 registry: eight disjoint tranches plus24 targeted records',
                 configuration_code_pin=file_sha(ROOT / 'apoly/theory266_bulk_selection.py'),
                 baseline_publication_pins={p: file_sha(ROOT / p) for p in (
                     'theory265-publication.json', 'atlas-deltas/theory265/atlas/manifest.json',
                     'atlas-deltas/theory265/grammar-manifest.json')})
        data = json_data(d)
    install(path, data)


def configure():
    reader.BASELINE = BASELINE
    reader.PRIOR = PRIOR
    reader.SEED = 'Theory266-ninth-disjoint-source-role-frame-2026-09-25-v1'
    for key, suffix in [('MANIFEST', 'selection-frame-v1.json'),
                        ('RECORDS', 'selection-frame-records-v1.jsonl.gz'),
                        ('FAMILIES', 'selection-frame-families-v1.json'),
                        ('CHECKS', 'selection-frame-rule-checks-v1.jsonl.gz'),
                        ('EXCEPTIONS', 'selection-frame-exceptions-v1.json'),
                        ('PROBE', 'selection-frame-probe-v1.json')]:
        setattr(reader, key, 'adjudication/theory266/' + suffix)
    reader.exclusion = exclusion
    reader.install = current_install


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['prepare', 'probe'])
    args = parser.parse_args()
    configure()
    if args.command == 'prepare':
        reader.prepare(ROOT.parent / 'wiring-assist/batch-006-search.sqlite')
    else:
        reader.probe()
