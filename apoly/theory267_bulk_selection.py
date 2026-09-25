"""Final historical source-role frame: every remaining record, no promotion."""
import argparse
import json
from collections import Counter

import theory263_bulk_selection as reader
from theory257_adjudication import ROOT, file_sha, install, json_data

BASELINE = 'adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c'
OLD = 'adjudication/theory266/operational-records-v1.jsonl.gz'
PRIOR = 'adjudication/theory266/coverage-v1.json'
_choose = reader.choose


def exclusion():
    coverage = reader.read_json(PRIOR)
    assert coverage['historical_population'] == 279845
    assert coverage['combined_reviewed'] == 251907
    assert coverage['combined_registry']['path'] == OLD
    assert file_sha(ROOT / OLD) == coverage['combined_registry']['sha256']
    rows = reader.read_gzip(OLD)
    ids = {(r['collection'], r['id']) for r in rows}
    assert len(ids) == len(rows) == len({r['id'] for r in rows}) == 251907
    return ids, {p: file_sha(ROOT / p) for p in (OLD, PRIOR)}


def choose_all(rows, quotas, excluded):
    remaining = Counter((r['collection'], r['stratum']) for r in rows
                        if (r['collection'], r['record_id']) not in excluded)
    adjusted = [{**q, 'selected': remaining[q['collection'], q['era']]}
                for q in quotas]
    chosen, strata = _choose(rows, adjusted, excluded)
    assert len(chosen) == 27938
    assert all(q['selected'] == q['eligible_population'] for q in strata)
    return chosen, strata


def current_install(path, data):
    if path == reader.MANIFEST:
        d = json.loads(data)
        d.pop('exclusion_equals_five_prior_selections_plus_targeted24', None)
        d.update(schema='Theory267FinalDisjointFrame-v1',
                 exclusion_definition='exact Theory266 historical registry',
                 selection_algorithm='all remaining historical records, hashed order within inherited strata',
                 sampling_interpretation='complete remaining frame; not independent mathematical claims',
                 configuration_code_pin=file_sha(ROOT / 'apoly/theory267_bulk_selection.py'),
                 baseline_publication_pins={p: file_sha(ROOT / p) for p in (
                     'theory266-publication.json', 'atlas-deltas/theory266/atlas/manifest.json',
                     'atlas-deltas/theory266/grammar-manifest.json')})
        data = json_data(d)
    install(path, data)


def configure():
    reader.BASELINE = BASELINE
    reader.PRIOR = PRIOR
    reader.TARGET = 27938
    reader.SEED = 'Theory267-final-disjoint-source-role-frame-2026-09-25-v1'
    for key, suffix in [('MANIFEST', 'selection-frame-v1.json'),
                        ('RECORDS', 'selection-frame-records-v1.jsonl.gz'),
                        ('FAMILIES', 'selection-frame-families-v1.json'),
                        ('CHECKS', 'selection-frame-rule-checks-v1.jsonl.gz'),
                        ('EXCEPTIONS', 'selection-frame-exceptions-v1.json'),
                        ('PROBE', 'selection-frame-probe-v1.json')]:
        setattr(reader, key, 'adjudication/theory267/' + suffix)
    reader.exclusion = exclusion
    reader.choose = choose_all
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
