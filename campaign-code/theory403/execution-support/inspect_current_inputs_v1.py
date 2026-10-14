#!/usr/bin/env python3
"""Read-only current-input inventory; no opening, source reading, or credit.

Prints an advisory JSON packet. Counts are derived from pinned successor
operands rather than copied from inherited scope headers.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import gzip
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]


def pin(path):
    p = ROOT / path
    if p.is_symlink() or not p.resolve().is_relative_to(ROOT):
        raise ValueError("Nonliteral input: " + path)
    raw = p.read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(value):
    if isinstance(value, dict):
        if pin(value['path']) != value:
            raise ValueError("Changed exact pin: " + value['path'])
        value = value['path']
    raw = (ROOT / value).read_bytes()
    return json.loads(gzip.decompress(raw) if value.endswith('.gz') else raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pointer', default='research-frontier-current.json')
    args = parser.parse_args()
    pointer = read(args.pointer)
    scope = read(pointer['commitment_scope'])
    operative = read(scope['operative_binding_view'])
    pair_list = list(map(tuple, operative['operative_pairs']))
    pairs = set(pair_list)
    completed = set(map(tuple, operative['completed_local_pairs']))
    if len(pairs) != len(pair_list) or pairs & completed:
        raise ValueError('Duplicate or simultaneously pending/completed binding')
    inputs = scope['complete_current_inputs']
    portfolio = read(inputs['portfolio'])
    sources = read(inputs['source_followups'])
    coverage = read(pointer['current_receiver_coverage'])
    pending_rows = [r for r in coverage['rows'] if (r['commitment_id'], r['facet_id']) in pairs]
    if {(r['commitment_id'], r['facet_id']) for r in pending_rows} != pairs:
        raise ValueError('Current coverage does not cover exact pending operands')
    pending_contexts = {i for row in pending_rows for i in row['all_context_indices']}
    supplements = []
    for ref in pointer.get('pending_discussion_supplements', []):
        doc = read(ref)
        ids = [row['id'] for row in doc['next_tests']]
        if ids != doc['mandatory_question_ids'] or len(ids) != len(set(ids)):
            raise ValueError('Discussion mandatory identities differ')
        supplements.append(dict(pin=ref, mandatory_question_ids=ids,
            next_tests=doc['next_tests'], source_followups=doc['source_followups'],
            opening_integration_required=doc['opening_integration_required']))
    counts = dict(parents=len(scope['questions']), pending_bindings=len(pairs),
        pending_facets=len({facet for _, facet in pairs}), completed_local_bindings=len(completed),
        pending_contexts=len(pending_contexts), existing_successor_tests=len(portfolio['tests']),
        literal_source_actions=len(sources['source_actions']),
        supplemental_sources=len(sources['additional_source_followups']),
        new_discussion_questions=sum(len(d['mandatory_question_ids']) for d in supplements))
    result = dict(schema='Theory403ExecutionInputInventory-v1',
        status='ADVISORY-INVENTORY-NOT-OPENED', automatic_promotions=0,
        root_adjudicated=False, mathematical_execution_credit=0, source_execution_credit=0,
        repository_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        pointer=pin(args.pointer), full_scope=pointer['commitment_scope'],
        operative_bindings=scope['operative_binding_view'], current_coverage=pointer['current_receiver_coverage'],
        portfolio=inputs['portfolio'], source_portfolio=inputs['source_followups'],
        counts_derived_from_operands=counts, inherited_scope_counts_do_not_reuse=scope.get('counts'),
        pending_discussion_supplements=supplements,
        operational_search=pointer['operational_search'], current_manual=pointer['current_manual'],
        rule='Preserve existing questions, exact pending pairs, completed inputs, every source action and full tests. New discussion tests require substantive attempts; old tests alone are not coverage.',
        qualification='This inventory validates only directly consumed pins and operand identities. It neither opens a campaign nor verifies mathematical completeness or closes an obligation.')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
