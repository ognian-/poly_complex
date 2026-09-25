"""Receiver/polarity/obligation-aware SOURCE PROPOSALS, never native typing.

The full historical index and lexical scoring are unchanged.  Only a frozen,
explicitly reviewed 52-card slice has semantic reading annotations.  All other
cards are unknown, not mathematically rejected.  No constructor is imported
or invoked by this pilot beyond the existing lexical index's import graph.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = 'adjudication/theory267/operational-records-v1.jsonl.gz'
ANNOTATIONS = 'theory269-retrieval-annotations.json'
FREEZE = 'theory269-retrieval-freeze.json'
POLARITIES = {'supplied-witness', 'missing-witness', 'condition', 'separator', 'unknown'}
POLICY = {
    'candidate_pool_cap': 64, 'review_cap_per_arm': 4,
    'baseline': 'unchanged DeterministicTextIndex(concepts=True), first four of same top64',
    'guarded': 'for each requested polarity select first reviewed same-scope card with unused semantic-obligation group; then at most one unknown audit card; remaining slots abstain',
    'protected_top1': False, 'unknown_audit_slots_max': 1,
    'cross_receiver': 'transfer debt; excluded only from same-scope slots, not a mathematical rejection',
    'unknown': 'unreviewed receiver or polarity; source-review debt, never mismatch evidence',
    'grouping': 'manually reviewed proposal-obligation names, not source paths or mathematical object equality',
    'automatic_promotions': 0, 'native_bindings': 0,
}
QUESTIONS = [
    {'id': 'N1', 'receiver_scope': 'higher-chow-localization',
     'question': 'A localization boundary is a nonzero admissible chain but no evaluated regulator is supplied. What prevents inferring a nonzero Chow class after quotienting by the ambient image?',
     'polarities': ['separator', 'missing-witness', 'condition', 'supplied-witness'],
     'retained_debt': 'actual cycle, ambient image, comparison map and nontriviality detector remain query-instance inputs'},
    {'id': 'N2', 'receiver_scope': 'solid-module-comparison',
     'question': 'A countable tower of noncompact solid modules is unbounded above. Does category dualizability or a linearly compact field tensor formula supply the objectwise inverse limit comparison?',
     'polarities': ['condition', 'separator', 'missing-witness', 'supplied-witness'],
     'retained_debt': 'actual solid coefficient, tower, degree bounds and exchange map are not supplied by reading-scope equality'},
    {'id': 'N3', 'receiver_scope': 'ordinary-AC-ordered-relators',
     'question': 'With an atom cap on ordered free group relator paths, does an abstract presentation diamond provide a paid change of representative witness?',
     'polarities': ['supplied-witness', 'separator', 'condition', 'missing-witness'],
     'retained_debt': 'actual relators, move table, ordered target, cost caps and native certificate remain required'},
    {'id': 'N4', 'receiver_scope': 'weighted-finite-graph-laplacian',
     'question': 'For the endpoint centre partition of a three vertex path, can an equitable quotient preserve the vertical Laplacian eigenmode as well as block constant vectors?',
     'polarities': ['condition', 'separator', 'supplied-witness', 'missing-witness'],
     'retained_debt': 'actual graph weights, partition matrix, inner product and intertwiner must be supplied and checked'},
    {'id': 'N5', 'receiver_scope': 'mellin-residue-contour',
     'question': 'At a Mellin pole of order three, which derivatives of the regular factor enter the residue, and what contour, chamber and branch data are still needed?',
     'polarities': ['condition', 'missing-witness', 'separator', 'supplied-witness'],
     'retained_debt': 'actual meromorphic family, ordered contour, branch and chamber data are not instantiated'},
    {'id': 'N6', 'receiver_scope': 'finite-group-module-comparison',
     'question': 'In characteristic two, can an involution be averaged to identify two graded Chow modules solely because their dimensions agree? Which action and coefficient guards are needed?',
     'polarities': ['separator', 'condition', 'missing-witness', 'supplied-witness'],
     'retained_debt': 'the coefficient field, actual group actions and intertwiner remain independent inputs; no Reynolds operator manufactured'},
]
CALIBRATION = [
    ('moving-cycle-is-not-relator-move', 'T239-SCHEMA-MOVECYCLEINLOCALCHART', 'ordinary-AC-ordered-relators', 'supplied-witness', 'cross-receiver-debt'),
    ('grove-corpus-is-not-integer-factors', 'dcc-stability-corpus', 'arithmetic-Lucas-certificate', 'condition', 'cross-receiver-debt'),
    ('ETP-is-not-Laplacian-input', 'P1099', 'weighted-finite-graph-laplacian', 'condition', 'cross-receiver-debt'),
    ('class-sizes-are-not-module-dimensions', 'coord-s8-class-sizes', 'finite-group-module-comparison', 'supplied-witness', 'cross-receiver-debt'),
    ('category-is-not-object-duality', 'T232-ADJ-033', 'solid-module-comparison', 'condition', 'cross-receiver-debt'),
    ('condensed-is-not-Hodge', 'T227-RESIDUAL-BENCHMARK-COND-FINITE-FREE-COMPARISON', 'hodge-algebraic-cycle-span', 'supplied-witness', 'cross-receiver-debt'),
    ('nontriviality-gate-is-not-witness', 'T136-WORK-4601', 'higher-chow-localization', 'supplied-witness', 'polarity-debt'),
    ('open-Hodge-producer-is-not-witness', 'T161-OPEN-016', 'hodge-algebraic-cycle-span', 'supplied-witness', 'polarity-debt'),
    ('unspecified-presentation-is-unknown', 'c437', 'ordinary-AC-ordered-relators', 'supplied-witness', 'source-review-debt'),
]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def file_sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def source_payload(source, cache):
    path = source['path']
    if path not in cache:
        raw = (ROOT / path).read_bytes()
        cache[path] = raw
    raw = cache[path]
    if hashlib.sha256(raw).hexdigest() != source['sha256']:
        raise ValueError('changed source digest: ' + path)
    value = json.loads(raw.splitlines()[source['line'] - 1]) if 'line' in source else json.loads(raw)
    pointer = source.get('json_pointer', '')
    for key in pointer.split('/')[1:] if pointer else []:
        key = key.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def load_annotations(check_sources=True):
    packet = json.loads((ROOT / ANNOTATIONS).read_text())
    annotations = {}
    cache = {}
    for ann in packet['annotations']:
        if ann['id'] in annotations or ann['receiver_status'] not in ('known', 'unknown'):
            raise ValueError('duplicate annotation or invalid receiver status')
        if bool(ann['receiver_scopes']) != (ann['receiver_status'] == 'known'):
            raise ValueError('unknown receiver cannot claim a known scope')
        if not ann['polarities'] or not set(ann['polarities']) <= POLARITIES:
            raise ValueError('unknown polarity declaration')
        if not ann['semantic_obligation'] or ann['automatic_promotions'] != 0 or ann['query_instance_supplied']:
            raise ValueError('proposal-only annotation invariant')
        if check_sources and digest(source_payload(ann['source'], cache)) != ann['source_payload_sha256']:
            raise ValueError('changed source pointer payload: ' + ann['id'])
        annotations[ann['id']] = ann
    if check_sources:
        for path, sha in packet['support_pins'].items():
            if file_sha(path) != sha:
                raise ValueError('changed annotation support: ' + path)
    return packet, annotations


def assess(card, annotations, receiver, wanted=None):
    ann = annotations.get(card['id'])
    if ann is None:
        return {'status': 'source-review-debt', 'annotation': 'absent',
                'polarities': ['unknown'], 'semantic_obligation': None,
                'mathematical_rejection': False, 'executable': False}
    if ann['source'] != card['source']:
        raise ValueError('annotation source binding changed: ' + card['id'])
    if ann['receiver_status'] == 'unknown':
        status = 'source-review-debt'
    elif receiver not in ann['receiver_scopes']:
        status = 'cross-receiver-debt'
    elif ann['polarities'] == ['unknown']:
        status = 'source-review-debt'
    elif wanted is not None and wanted not in ann['polarities']:
        status = 'polarity-debt'
    else:
        status = 'reviewed-same-scope-lead'
    return {'status': status, 'annotation': 'reviewed',
            'receiver_scopes': ann['receiver_scopes'], 'polarities': ann['polarities'],
            'semantic_obligation': ann['semantic_obligation'],
            'scope_note': ann['scope_note'], 'query_instance_supplied': False,
            'mathematical_rejection': False, 'executable': False}


def choose(pool, question, annotations):
    if len(pool) > POLICY['candidate_pool_cap'] or len({c['id'] for c in pool}) != len(pool):
        raise ValueError('bounded distinct candidate pool required')
    assessed = [(card, assess(card, annotations, question['receiver_scope'])) for card in pool]
    selected, trace, used_groups = [], [], set()
    for polarity in question['polarities']:
        if polarity not in POLARITIES - {'unknown'}:
            raise ValueError('explicit requested polarity required')
        found = next(((card, status) for card, status in assessed
            if status['status'] == 'reviewed-same-scope-lead'
            and polarity in status['polarities'] and status['semantic_obligation'] not in used_groups), None)
        if found:
            card, status = found
            selected.append({'id': card['id'], 'proposal_role': polarity, 'assessment': status})
            used_groups.add(status['semantic_obligation'])
        trace.append({'requested_polarity': polarity, 'selected': found[0]['id'] if found else None,
                      'unfilled_means': 'no reviewed matching source in frozen top64; not a missing theorem proof'})
        if len(selected) == POLICY['review_cap_per_arm']:
            break
    if len(selected) < POLICY['review_cap_per_arm']:
        unknown = next(((c, a) for c, a in assessed if a['status'] == 'source-review-debt'
                        and (a['semantic_obligation'] is None or a['semantic_obligation'] not in used_groups)), None)
        if unknown:
            card, status = unknown
            selected.append({'id': card['id'], 'proposal_role': 'unknown-audit', 'assessment': status})
    return {'selected': selected, 'role_trace': trace,
            'unfilled_review_slots': POLICY['review_cap_per_arm'] - len(selected),
            'candidate_assessments': [{'id': c['id'], **a} for c, a in assessed],
            'candidate_status_counts': dict(Counter(a['status'] for _, a in assessed)),
            'abstention_scope': 'only the supplied annotation slice, receiver-family label, top64 pool and four-card cap',
            'automatic_promotions': 0, 'native_bindings': 0}


def freeze():
    packet, _ = load_annotations()
    files = [REGISTRY, ANNOTATIONS, 'apoly/theory269_retrieval.py', 'apoly/test_theory269_retrieval.py',
             'apoly/theory267_retrieval.py', 'apoly/theory266_retrieval.py',
             'apoly/theory258_search.py', 'apoly/theory258_lowering.py',
             'theory268-retrieval-freeze.json', 'theory268-retrieval-independent-review.json',
             'theory268-manual-independent-review.md']
    return {'schema': 'Theory269GuardedSourcePortfolioFreeze-v1',
            'baseline_commit': '33ab367f6ba307a31ec868f85157ea780819ee3c',
            'registry': REGISTRY, 'historical_registry_records': 279845,
            'policy': POLICY, 'questions': QUESTIONS, 'calibration': CALIBRATION,
            'pins': {p: file_sha(p) for p in files},
            'annotation_source_pins': {a['source']['path']: a['source']['sha256'] for a in packet['annotations']},
            'source_review_preparation': packet['preparation'],
            'exposure': 'New question texts frozen before querying; author knows all predecessor families and52 selected cards. Not blind, temporal or whole-lineage held-out evaluation.',
            'equal_budget_scope': 'same top64 lexical candidates and at most4 displayed cards per arm;52-card source annotation is extra preparation, not equal human information or an all-in efficiency comparison',
            'automatic_promotions': 0, 'native_bindings': 0}


def run():
    frozen = json.loads((ROOT / FREEZE).read_text())
    if json.loads(json.dumps(freeze())) != frozen:
        raise ValueError('prospective freeze changed')
    packet, annotations = load_annotations()
    from theory266_retrieval import role_rows
    from theory267_retrieval import DeterministicTextIndex
    index = DeterministicTextIndex(role_rows(REGISTRY), concepts=True)
    if len(index.rows) != frozen['historical_registry_records']:
        raise ValueError('historical registry denominator changed')
    for rid, ann in annotations.items():
        if rid not in index.rows or index.rows[rid]['source'] != ann['source']:
            raise ValueError('annotation not bound to indexed source: ' + rid)
    questions, checked_sources = [], {}
    for q in frozen['questions']:
        raw = index.search(q['question'], limit=POLICY['candidate_pool_cap'])
        pool = raw['portfolio']
        for card in pool:
            path = card['source']['path']
            if path not in checked_sources:
                checked_sources[path] = file_sha(path)
            if checked_sources[path] != card['source']['sha256']:
                raise ValueError('retrieved source changed: ' + path)
        guarded = choose(pool, q, annotations)
        baseline = [card['id'] for card in pool[:4]]
        additions = [item for item in guarded['selected'] if item['id'] not in baseline]
        questions.append({**q, 'pool': pool, 'pool_digest': digest(pool),
            'before_pool_cap': raw['before_cap'], 'lost_to_pool_cap': raw['lost_to_cap'],
            'baseline_ids': baseline, 'guarded': guarded,
            'new_to_selection_reviewed_leads': [x for x in additions if x['proposal_role'] != 'unknown-audit'],
            'new_to_selection_unknown_audits': [x for x in additions if x['proposal_role'] == 'unknown-audit'],
            'manual_usefulness_adjudication': 'pending; classifier does not assign mathematical usefulness'})
    calibrations = []
    for name, rid, receiver, wanted, expected in frozen['calibration']:
        outcome = assess(index.rows[rid], annotations, receiver, wanted)
        assert outcome['status'] == expected
        calibrations.append({'id': name, 'card': rid, 'receiver_scope': receiver,
                             'requested_polarity': wanted, 'assessment': outcome,
                             'expected_status': expected, 'passed': True,
                             'role': 'known exposed calibration, not fresh question outcome'})
    duplicate_ids = ['T159-NEGATIVE-006', 'T159-NEG-006-HodgeLaplacianIsNotCombinatorialLaplacianWithoutInnerProduct']
    dedup = choose([index.rows[rid] for rid in duplicate_ids],
                   {'receiver_scope': 'weighted-finite-graph-laplacian', 'polarities': ['separator', 'separator']}, annotations)
    assert len(dedup['selected']) == 1
    return {'schema': 'Theory269GuardedSourcePortfolioEvidence-v1', 'freeze_sha256': file_sha(FREEZE),
            'indexed_records': len(index.rows), 'annotations': len(annotations),
            'semantic_obligation_groups': len({a['semantic_obligation'] for a in annotations.values()}),
            'questions': questions, 'calibration': calibrations, 'duplicate_obligation_control': dedup,
            'source_file_digest_checks': checked_sources, 'all_pool_source_digests_match': True,
            'counts': {'questions': len(questions), 'candidate_pool_cap': 64, 'review_cap_per_arm': 4,
                       'baseline_slots': sum(len(q['baseline_ids']) for q in questions),
                       'guarded_slots': sum(len(q['guarded']['selected']) for q in questions),
                       'unknown_audit_slots': sum(x['proposal_role'] == 'unknown-audit' for q in questions for x in q['guarded']['selected']),
                       'new_to_selection_reviewed_leads': sum(len(q['new_to_selection_reviewed_leads']) for q in questions),
                       'unused_guarded_slots': sum(q['guarded']['unfilled_review_slots'] for q in questions)},
            'preparation': packet['preparation'], 'native_constructor_calls': 0,
            'source_records_made_executable': 0, 'automatic_promotions': 0,
            'whole_registry_annotation_coverage_claim': False, 'heldout_family_claim': False,
            'native_map_or_mathematical_rejection_from_tags': False,
            'manual_adjudication': 'main agent pending; source-scoped reading leads only'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    args = parser.parse_args()
    print(json.dumps(freeze() if args.freeze else run(), sort_keys=True, indent=2))
