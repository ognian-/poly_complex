"""Seventh disjoint frame: explicit configuration of the frozen T263 reader.

Reuses its source-role applicability engine, not its adjudication or authority.
All output paths are rebound before invoking it; no predecessor bytes change.
"""
import argparse
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
import theory263_bulk_selection as reader

BASELINE = 'fd165178f92bef25e3849008eeae6318cf1cdd87'
PRIOR = 'adjudication/theory263/coverage-v1.json'
OLD = 'adjudication/theory263/operational-records-v1.jsonl.gz'


def exclusion():
    coverage = reader.read_json(PRIOR)
    if coverage['combined_reviewed'] != 167946 or coverage['historical_population'] != 279845:
        raise ValueError('inherited denominator changed')
    if coverage['combined_registry']['path'] != OLD or file_sha(ROOT/OLD) != coverage['combined_registry']['sha256']:
        raise ValueError('prior registry changed')
    rows = reader.read_gzip(OLD)
    ids = {(r['collection'], r['id']) for r in rows}
    if len(ids) != len(rows) or len(rows) != 167946 or len({r['id'] for r in rows}) != len(rows):
        raise ValueError('prior registry uniqueness/count failed')
    return ids, {PRIOR: file_sha(ROOT/PRIOR), OLD: file_sha(ROOT/OLD)}


def configure():
    reader.BASELINE = BASELINE
    reader.SEED = 'Theory264-seventh-disjoint-source-role-frame-2026-09-25-v1'
    reader.PRIOR = PRIOR
    for key in ('MANIFEST', 'RECORDS', 'FAMILIES', 'CHECKS', 'EXCEPTIONS', 'PROBE'):
        setattr(reader, key, getattr(reader, key).replace('theory263/', 'theory264/'))
    reader.exclusion = exclusion
    normalized = 'adjudication/theory264/selection-frame-v2.json'
    if (ROOT/normalized).exists():
        reader.MANIFEST = normalized


def main(command):
    configure()
    if command == 'prepare':
        reader.prepare(ROOT.parent/'wiring-assist/batch-006-search.sqlite')
        install('theory264-bulk-frame-note.json', json_data({
            'schema': 'Theory264FrameConfiguration-v1', 'baseline_commit': BASELINE,
            'frame': reader.MANIFEST, 'historical_population': 279845,
            'excluded': 167946, 'selected': 27987,
            'legacy_schema_note': 'T263 engine/schema names retained as reader version only; exclusion_equals_five_prior_selections_plus_targeted24 is a legacy field and NOT asserted for this seventh frame.',
            'exclusion_definition': 'exact full T263 operational registry, six tranches plus 24 targeted records',
            'current_pins': {p: file_sha(ROOT/p) for p in (OLD, PRIOR,
                'atlas-deltas/theory263/atlas/manifest.json', 'atlas-deltas/theory263/grammar-manifest.json',
                'apoly/theory264_bulk_selection.py')},
            'automatic_promotions': 0, 'source_roles_adjudicated': 0}))
    elif command == 'normalize':
        old = reader.read_json('adjudication/theory264/selection-frame-v1.json')
        old.pop('exclusion_equals_five_prior_selections_plus_targeted24')
        old['schema'] = 'Theory264SeventhDisjointStratifiedFrame-v2'
        old['exclusion_equals_six_selections_plus_targeted24'] = True
        old['configuration_code_pin'] = file_sha(ROOT/'apoly/theory264_bulk_selection.py')
        old['legacy_frame_retained'] = {
            'path': 'adjudication/theory264/selection-frame-v1.json',
            'sha256': file_sha(ROOT/'adjudication/theory264/selection-frame-v1.json'),
            'correction': 'Reader-version schema and stale exclusion-description boolean; selected payloads, exclusion set and all computed counts unchanged.'}
        install('adjudication/theory264/selection-frame-v2.json', json_data(old))
    else:
        reader.probe()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('command', choices=['prepare', 'normalize', 'probe'])
    main(parser.parse_args().command)
