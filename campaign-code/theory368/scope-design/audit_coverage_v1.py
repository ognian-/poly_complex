#!/usr/bin/env python3
"""Portable scoped coverage gate. Record consistency never proves mathematics.

Owner packets may reuse common pinned mathematical evidence, but every original
receiver incidence must state its own application, guards and residual. Default
execution is INCOMPLETE, never an automatic campaign closure.
"""
from pathlib import Path
import argparse
from collections import Counter

from common_v1 import ROOT, OWN, digest, pin, read, Resolver, write_new, zero_invariant

VIEW = 'campaign-code/theory368/scope-design/assignment-view-v1.json'


def required_attempt(row, label, resolver, problems, require_current):
    attempt = row.get('substantive_attempt')
    if not isinstance(attempt, dict) or attempt.get('kind') not in ('construction','source-mechanism','prospective-probe'):
        problems.append(label + ': missing actual substantive attempt'); return
    for field in ('receiver_local_work','evidence','authority','atlas_disposition','remaining_operand','reopening_conditions','changes'):
        if field not in attempt or (field != 'changes' and not attempt[field]):
            problems.append(label + ': missing ' + field)
    if attempt.get('atlas_disposition') not in ('published-typed-result','guarded-candidate','bounded-obstruction','explained-unchanged-receiver'):
        problems.append(label + ': missing typed actual atlas disposition')
    if attempt.get('blocked'):
        if not attempt.get('exact_missing_input') or not attempt.get('registered_producer_commitment_ids'):
            problems.append(label + ': blocked pass lacks exact registered producer/input')
    changes = attempt.get('changes', {})
    if not all(isinstance(changes.get(k), list) for k in ('lines','inputs','commitment_ids')):
        problems.append(label + ': missing explicit changed-input declaration')
    if not row.get('preserved_guards'):
        problems.append(label + ': receiver-specific guards absent')
    if require_current and not row.get('actual_current_watch'):
        problems.append(label + ': later current changed-producer/source/guard pass pending')
    try:
        resolver.verify_document(attempt)
        if row.get('actual_current_watch'):
            resolver.verify_pin(row['actual_current_watch'])
    except (ValueError, KeyError, OSError) as exc:
        problems.append(label + ': invalid evidence: ' + str(exc))
    if row.get('parent_closed') or row.get('full_parent_closed'):
        problems.append(label + ': broad closure needs a separate root adjudication of original completion test')


def audit(packet_paths=(), require_current=False):
    view = read(VIEW)
    resolver = Resolver(view['scopes'])
    expected_pairs = {(r['parent'], fid): r['full_interpretation']
                      for fid, f in view['operative_facets'].items() for r in f['interpretations']}
    expected = dict(parents=set(view['parents']), receiver_incidences=set(expected_pairs),
        candidates=set(view['pending_candidates']), auxiliary=set(view['auxiliary_requests']),
        manual_actions=set(view['inherited_manual_source_actions']))
    seen = {k: Counter() for k in expected}
    packets, problems = [], []
    for path in packet_paths:
        packet = read(path)
        zero_invariant(packet)
        if packet.get('schema') != 'Theory368OwnerReceiverCoverage-v1':
            problems.append(path + ': wrong packet schema'); continue
        owner = packet.get('owner')
        if owner not in set(view['primary_parent_owner'].values()):
            problems.append(path + ': unknown owner'); continue
        for row in packet.get('parent_attempts', []):
            cid = row['parent']
            label = owner + '/parent/' + cid
            seen['parents'][cid] += 1
            if cid not in view['parents']:
                problems.append(label + ': invented parent'); continue
            if view['primary_parent_owner'][cid] != owner:
                problems.append(label + ': not assigned primary owner')
            if row.get('full_original_parent_ref') != view['parents'][cid]['full_parent']:
                problems.append(label + ': dropped/exchanged original full parent reference')
            if row.get('original_question') != view['parents'][cid]['question'] or row.get('completion_test') != view['parents'][cid]['completion_test']:
                problems.append(label + ': original broader question/completion test narrowed')
            required_attempt(row, label, resolver, problems, require_current)
        for row in packet.get('receiver_facet_applications', []):
            pair = (row['parent'], row['facet_id'])
            label = owner + '/incidence/' + '/'.join(pair)
            seen['receiver_incidences'][pair] += 1
            if pair not in expected_pairs:
                problems.append(label + ': invented receiver incidence'); continue
            if view['primary_parent_owner'][pair[0]] != owner:
                problems.append(label + ': not assigned receiver owner')
            if row.get('full_original_interpretation_ref') != expected_pairs[pair]:
                problems.append(label + ': exchanged/dropped literal current receiver')
            if not row.get('all_historical_variants_consulted'):
                problems.append(label + ': full historical variant applicability not stated')
            required_attempt(row, label, resolver, problems, require_current)
        for field, kind, id_field in [('candidate_attempts','candidates','facet_id'),
                                      ('auxiliary_attempts','auxiliary','request_id'),
                                      ('manual_action_attempts','manual_actions','request_id')]:
            for row in packet.get(field, []):
                ident = row[id_field]
                label = owner + '/' + kind + '/' + ident
                seen[kind][ident] += 1
                if ident not in expected[kind]:
                    problems.append(label + ': invented request'); continue
                required_attempt(row, label, resolver, problems, require_current)
        packets.append(dict(owner=owner, packet=pin(path)))
    missing = {k: sorted(expected[k] - set(seen[k])) for k in expected}
    invented = {k: sorted(set(seen[k]) - expected[k]) for k in expected}
    duplicates = {k: sorted(ident for ident, n in seen[k].items() if n > 1)
                  for k in ('parents','receiver_incidences')}
    status = 'PASS' if not problems and not any(missing.values()) and not any(invented.values()) and not any(duplicates.values()) else 'INCOMPLETE'
    return dict(schema='Theory368PortableCompleteCoverageAudit-v1', status=status,
        automatic_promotions=0, complete_assignment=pin(VIEW), packets=packets,
        expected_counts={k:len(v) for k,v in expected.items()},
        observed_counts={k:len(v) for k,v in seen.items()},
        missing=missing, invented=invented, duplicated_primary_coverage=duplicates,
        problems=problems, require_later_current_watch=require_current,
        root_mathematical_adjudication_still_required=True,
        official_commitment_ledger_closure_still_required=True,
        successor_scope_full_conservation_still_required=True,
        campaign_closure_claimed=False, mathematical_promotions=0,
        authority='Structural evidence/coverage check only; neither scheduler text nor agreement proves receiver mathematics.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--packet', action='append', default=[])
    parser.add_argument('--require-current-watch', action='store_true')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = audit(args.packet, args.require_current_watch)
    write_new(args.output, result)
    print({k:result[k] for k in ('status','expected_counts','observed_counts')})
    raise SystemExit(0 if result['status'] == 'PASS' else 2)
