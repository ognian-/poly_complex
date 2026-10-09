#!/usr/bin/env python3
"""Independently reconstruct full continuity inventory from immutable scope."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import argparse
import sys

from common_v1 import (ROOT, OWN, digest, pin, pointer, read, Resolver, walk,
                       write_new, zero_invariant)


def verify(view_path):
    v = read(view_path)
    zero_invariant(v)
    if v['schema'] != 'Theory368LosslessCompactScopeAssignment-v1':
        raise ValueError('Wrong assignment schema')
    resolver = Resolver(v['scopes'])
    scope = resolver.resolve(v['complete_scope_reference'])
    parents = {q['commitment_id']: q for q in scope['questions']}
    if len(parents) != len(scope['questions']) or set(parents) != set(v['parents']):
        raise ValueError('Duplicate, dropped or invented original parent')
    observations = defaultdict(list)
    variants = defaultdict(set)
    historical_members = defaultdict(set)
    latest = {}
    raw_current = 0
    candidate_ids = set()
    candidate_members = defaultdict(set)
    action_count = 0
    for qi, q in enumerate(scope['questions']):
        cid, qp = q['commitment_id'], '/questions/' + str(qi)
        p = v['parents'][cid]
        if p['question'] != q['question'] or p['completion_test'] != q['completion_test'] or p['original_registered_next_action'] != q['original_registered_next_action']:
            raise ValueError('Original registered parent narrowed')
        if resolver.resolve(p['full_parent']) != q or set(p['every_parent_field_reference']) != set(q):
            raise ValueError('Whole parent or field coverage lost')
        for k, ref in p['every_parent_field_reference'].items():
            if resolver.resolve(ref) != q[k]:
                raise ValueError('Changed original parent field')
        for address, row in walk(q, qp):
            if 'facet_id' in row:
                fid, h = row['facet_id'], digest(row)
                variants[fid].add(h)
                historical_members[fid].add(cid)
                observations[fid].append((cid, address, h))
        for row in q['current_facet_receiver_interpretations']:
            raw_current += 1
            latest[(cid, row['facet_id'])] = row
        for c in q.get('pending_candidate_extensions', []):
            candidate_ids.add(c['facet_id'])
            candidate_members[c['facet_id']].add(cid)
        action_count += len(q.get('accepted_current_search_actions_from_theory367', []))
    if set(variants) != set(v['facet_records']):
        raise ValueError('Historical facet set lost')
    for fid, hashes in variants.items():
        row = v['facet_records'][fid]
        if hashes != {r['canonical_sha256'] for r in row['variants']} or historical_members[fid] != set(row['parents']):
            raise ValueError('Full historical variant or parent binding lost')
        recorded = [(r['parent'], r['json_pointer'], r['canonical_sha256']) for r in row['occurrences']]
        if Counter(recorded) != Counter(observations[fid]):
            raise ValueError('Historical facet occurrence lost')
    actual = {(r['parent'], fid): resolver.resolve(r['full_interpretation'])
              for fid, f in v['operative_facets'].items() for r in f['interpretations']}
    if latest != actual:
        raise ValueError('Latest operative interpretation exchanged or omitted')
    if candidate_ids != set(v['pending_candidates']):
        raise ValueError('Candidate packet lost')
    if any(candidate_members[fid] != set(v['pending_candidates'][fid]['parents']) for fid in candidate_ids):
        raise ValueError('Candidate parent attachment lost')
    new = scope['new_discoveries_from_theory367']['facets']
    for f in new:
        if resolver.resolve(v['theory367_discovery_records'][f['facet_id']]) != f:
            raise ValueError('Root-adjudicated367 full discovery lost')
        for cid in f['parents']:
            if f not in parents[cid]['accepted_actual_math_facets_from_theory367'] or (cid, f['facet_id']) not in actual:
                raise ValueError('New367 facet attachment or current incidence lost')
    counts = dict(parents=len(parents), historical_facet_ids=len(variants),
        full_canonical_variants=sum(map(len, variants.values())),
        historical_facet_parent_attachments=sum(map(len, historical_members.values())),
        full_facet_occurrences=sum(map(len, observations.values())),
        operative_facet_ids=len({fid for _, fid in latest}),
        operative_parent_facet_incidences=len(latest), raw_current_interpretation_rows=raw_current,
        candidate_packets=len(candidate_ids), auxiliary_requests=len(v['auxiliary_requests']),
        new_theory367_facets=len(new), new_theory367_attachments=sum(len(f['parents']) for f in new),
        inherited_manual_source_actions=action_count,
        mathematical_owners=len(set(v['primary_parent_owner'].values())))
    counts['complete_prospective_request_units'] = sum(counts[k] for k in ('parents','operative_facet_ids','candidate_packets','auxiliary_requests','inherited_manual_source_actions'))
    if counts != v['counts']:
        raise ValueError('Computed updated counts disagree with assignment')
    kinds = Counter(r['kind'] for r in v['auxiliary_requests'].values())
    if kinds != Counter({'cp-test': 9, 'prym-test': 9, 'cp-action': 5, 'old-route': 2, 'new-route': 4, 'topology-test': 7, 'ranking-test': 3}):
        raise ValueError('Auxiliary literal coverage lost')
    for a in v['auxiliary_requests'].values():
        if a['kind'] == 'prym-test':
            block = resolver.resolve(a['literal_text_carrier'])
            segment = a['literal_segment']
            if digest(block[segment['start']:segment['end']]) != segment['canonical_sha256']:
                raise ValueError('Prym literal substring was changed')
    resolver.verify_references(v)
    receipt = read(OWN / 'conservation-receipt-v1.json')
    vp = pin(view_path)
    owner_parents, owner_fids, owner_pairs = [], [], []
    for owner, o in receipt['owners'].items():
        resolver.verify_pin(o['context'])
        ctx = read(o['context']['path'])
        resolver.verify_references(ctx)
        owner_parents += ctx['primary_parents']
        owner_fids += ctx['primary_unique_operative_facet_ids']
        owner_pairs += [(r['parent'], fid) for fid, f in ctx['operative_facet_records'].items()
                        for r in f['owner_receiver_interpretations']]
        if ctx['complete_assignment_view'] != vp or any(v['primary_parent_owner'][cid] != owner for cid in ctx['primary_parents']):
            raise ValueError('Owner assignment container or primary parent differs')
    if len(owner_parents) != len(set(owner_parents)) or set(owner_parents) != set(parents):
        raise ValueError('Original parent ownership duplication or omission')
    if len(owner_fids) != len(set(owner_fids)) or set(owner_fids) != set(v['operative_facets']):
        raise ValueError('Operative coordination ownership duplication or omission')
    if len(owner_pairs) != len(set(owner_pairs)) or set(owner_pairs) != set(latest):
        raise ValueError('Receiver incidence assignment duplication or omission')
    prefix = scope['opening_prefix']
    raw = (ROOT / prefix['path']).read_bytes()[:prefix['bytes']]
    if sha256(raw).hexdigest() != prefix['sha256'] or len(raw.splitlines()) != scope['opening_event_count'] or not raw.endswith(b'\n'):
        raise ValueError('Frozen835 event prefix lost')
    return dict(schema='Theory368IndependentOpeningConservationAudit-v1', status='PASS',
        automatic_promotions=0, assignment_view=vp, counts=counts,
        opening_event_count=scope['opening_event_count'], opening_prefix=prefix,
        canonical_references_verified=len(resolver.checked_refs),
        auxiliary_kind_counts=dict(kinds), owner_receiver_incidences=len(owner_pairs),
        complete_original_questions_tests_actions_and_all_full_variants=True,
        complete_new367_discoveries_and_manual_actions=True,
        full_question_or_parent_closures=0, source_search_constructor_calls=0,
        global_or_source_mirror_mutations=0,
        authority='Independent structural conservation; root mathematics decides applicability and completion.')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--view', default='campaign-code/theory368/scope-design/assignment-view-v1.json')
    p.add_argument('--output', default='campaign-code/theory368/scope-design/independent-audit-v1.json')
    args = p.parse_args()
    result = verify(args.view)
    write_new(args.output, result)
    print(dict(status=result['status'], counts=result['counts'], canonical_references_verified=result['canonical_references_verified']))
