#!/usr/bin/env python3
"""Prepare unadmitted whole-row qualifications; root alone approves publication."""
from copy import deepcopy
from pathlib import Path
from hashlib import sha256
import argparse
import json

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_bytes())


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'),
                      allow_nan=False).encode()


def prepare(refinements, output):
    baseline = read('theory440-search-current-v2.json')['reviewed_frontier']
    old = {q['record_id']: q for q in read(baseline['current_receiver_qualifications']['path'])['qualifications']}
    for ref in baseline.get('qualification_overlays', []):
        old.update((q['record_id'], q) for q in read(ref['path'])['qualifications'])
    libraries = read(baseline['manifest']['path'])['libraries']
    records = {r['id']: r for lib in libraries for r in read(lib['records']['path'])['records']}
    rows = read(refinements)['refinements']
    if len(rows) != len({row['record_id'] for row in rows}):
        raise ValueError('Duplicate qualification target')
    qualified = []
    for row in rows:
        ident = row['record_id']
        prior = old.get(ident, records[ident])
        for key in ('new_statement', 'current_remaining_operand', 'current_next_exact_test'):
            if type(row.get(key)) is not str or not row[key].strip():
                raise ValueError('Missing actual qualification field: ' + key)
        if not row.get('new_guards') or not row.get('new_evidence'):
            raise ValueError('Actual new guards and evidence required')
        q = deepcopy(old.get(ident, {}))
        q.update(record_id=ident, historical_record_sha256=sha256(canonical(records[ident])).hexdigest(),
            inherited_qualification_context=deepcopy(prior),
            current_statement=(prior.get('current_statement', prior.get('statement')) +
                ' Current Theory441 refinement: ' + row['new_statement']),
            current_guards=list(dict.fromkeys(prior.get('current_guards', prior.get('guards', [])) + row['new_guards'])),
            current_remaining_operand=row['current_remaining_operand'],
            current_next_exact_test=row['current_next_exact_test'],
            native_execution=False, automatic_promotions=0)
        changes = row.get('superseded_guard_refinements', [])
        if len(changes) != len({c['previous_guard'] for c in changes}):
            raise ValueError('Duplicate guard supersession')
        for change in changes:
            if (change['previous_guard'] not in q['current_guards'] or
                    not change['reason'] or not change['evidence']):
                raise ValueError('Unjustified guard supersession')
            q['current_guards'].remove(change['previous_guard'])
            q['current_guards'].append(change['current_guard'])
        q['superseded_guard_refinements'] = deepcopy(changes)
        q['retained_residual'] = row['current_remaining_operand']
        refs = prior.get('evidence', []) + row['new_evidence'] + [p for c in changes for p in c['evidence']]
        bypath = {}
        for ref in refs:
            if ref['path'] in bypath and bypath[ref['path']] != ref:
                raise ValueError('Conflicting qualification evidence pins')
            raw = (ROOT / ref['path']).read_bytes()
            if len(raw) != ref['bytes'] or sha256(raw).hexdigest() != ref['sha256']:
                raise ValueError('Changed qualification evidence')
            bypath[ref['path']] = ref
        q['evidence'] = list(bypath.values())
        if 'current_actual_receiver' not in q:
            q['current_actual_receiver'] = records[ident]['actual_receiver']
        qualified.append(q)
    result = dict(schema='ReviewedRecordQualificationOverlay-v1',
        adjudicated_by='REQUIRED: root after review', root_adjudicated=False,
        qualifications=qualified,
        replaces_record_ids=sorted({row['record_id'] for row in rows} & set(old)),
        automatic_promotions=0)
    destination = (ROOT / output).resolve()
    if not destination.is_relative_to(HERE) or destination.exists():
        raise ValueError('Use a new versioned candidate under runtime/publication')
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refinements', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = prepare(args.refinements, args.output)
    print(json.dumps(dict(qualifications=len(result['qualifications']), root_adjudicated=False)))
