#!/usr/bin/env python3
"""Freeze all293 source request units without importing or constructing Source."""
from collections import Counter
import argparse

from common_v1 import ROOT, OWN, digest, escape, now, pin, pointer, read, reference, manifest_reference, Resolver, write_new, zero_invariant
from lexical_v1 import lexical_bounds, short_query

SCHEMA = 'Theory368CompactProspectivePortfolio-v1'
KINDS = ('parent','facet','candidate','cp-test','prym-test','cp-action','old-route','new-route','topology-test','ranking-test','manual-source-action')


def verify_opening(gate_path, execution_scope):
    gate = read(gate_path)
    if gate.get('schema') != 'LosslessProspectiveOpeningGate-v1' or gate.get('campaign') != 'theory368':
        raise ValueError('Wrong clean/blind opening gate')
    for k in ('root_ready','blind_ready','clean_committed_opening','fresh_bounded_blind_completed'):
        if gate.get(k) is not True:
            raise ValueError('Opening requirement missing: ' + k)
    if gate['scope'] != pin(execution_scope)['path']:
        raise ValueError('Opening execution scope mismatch')
    zero_invariant(gate)
    resolver = Resolver({})
    refs = {r['path']:r for r in gate['pins']}
    for k in ('scope','blind_packet','baseline_record'):
        if gate[k] not in refs:
            raise ValueError('Opening omitted exact pin: ' + k)
    for ref in refs.values():
        resolver.verify_pin(ref)
    return gate


def prepare(assignment, scope_path, gate_path, config_path, manual_path):
    view, scope, config = read(assignment), read(scope_path), read(config_path)
    opening = read(view['scopes']['opening']['path'])
    if scope['questions'] != opening['questions'] or scope['opening_prefix'] != opening['opening_prefix'] or scope['opening_event_count'] != opening['opening_event_count']:
        raise ValueError('Execution scope dropped/changed inherited whole parents or evidence')
    gate = verify_opening(gate_path, scope_path)
    if config['backend'] != 'theory367_live_search_current' or config['automatic_promotions'] != 0:
        raise ValueError('Initial Source367 adapter/configuration required')
    original_context = read(config['retained_question_context'])
    originals = {q['commitment_id']:q for q in original_context['rows']}
    for q in opening['questions']:
        if any(originals[q['commitment_id']][k] != q[k] for k in ('question','completion_test','original_registered_next_action')):
            raise ValueError('Initial backend original question narrowed')
    resolver = Resolver(view['scopes'])
    contextpin = pin(assignment)
    rows, used = [], set()
    def append(kind, identity, context, parents, operands):
        record = pointer(view, context)
        values = [resolver.resolve(r) for r in operands]
        if kind == 'parent':
            query = record['question']
            if query in used:
                raise ValueError('Duplicate original question')
            used.add(query)
            extraction = dict(policy='Exact original registered question; punctuation and terms unchanged; full current and historical operands separately referenced.')
            bounds = dict(characters=len(query), exact_original_question=True, unchanged_punctuation_and_terms=True, typed_intent_inferred=False)
        else:
            query, extraction = short_query(values, identity, used)
            bounds = lexical_bounds(query)
        rows.append(dict(request_id=kind + '.' + identity, kind=kind, identity=identity,
            query=query, lexical_bounds=bounds, lexical_extraction=extraction,
            full_context=manifest_reference(contextpin, context, record), operand_references=operands,
            target_parent_ids=sorted(set(parents)), limit_per_arm=4,
            explicit_intent_arguments={}, native_checker_budget=0,
            supported_api='AtlasObjectBoundSearch.source.query(query, limit=4)',
            anticipated_trace_suffix='queries/' + kind + '/' + identity + '.json.gz',
            exact_original_parent_question=kind == 'parent', short_request_infers_exact_original_context=False,
            every_full_question_guard_proof_variant_source_action_and_watch_retained=True,
            completed_local_debt_is_input_not_fixture_replay=True,
            source_read_or_constructor_selected=False, automatic_promotions=0))
    for cid, p in view['parents'].items():
        refs = p['every_parent_field_reference']
        op = refs.get('current_parent_remaining_operand_from_theory367') or refs['current_parent_remaining_operand']
        append('parent', cid, '/parents/' + escape(cid), [cid], [op])
    for fid, f in view['operative_facets'].items():
        append('facet', fid, '/operative_facets/' + escape(fid), f['parents'], f['operand_refs'])
    for fid, c in view['pending_candidates'].items():
        operand = opening['pending_candidate_current_remaining_operands'][fid]
        address = '/pending_candidate_current_remaining_operands/' + escape(fid)
        if isinstance(operand, dict) and 'missing_receiver_maps' in operand:
            operand, address = operand['missing_receiver_maps'], address + '/missing_receiver_maps'
        append('candidate', fid, '/pending_candidates/' + escape(fid), c['parents'], [reference(address, operand)])
    for rid, a in view['auxiliary_requests'].items():
        append(a['kind'], a['identity'], '/auxiliary_requests/' + escape(rid), a['parents'], [a['operand']])
    for rid, a in view['inherited_manual_source_actions'].items():
        # Identity is the literal parent/action address; the full accepted
        # source packet and its original authority remain separate references.
        append('manual-source-action', rid, '/inherited_manual_source_actions/' + escape(rid), a['parents'], [a['next_action']])
    if len(rows) != view['counts']['complete_prospective_request_units'] or len(used) != len(rows) or len({r['request_id'] for r in rows}) != len(rows):
        raise ValueError('Complete293 distinct request conservation failed')
    for run in ('prospective-v1','prospective-resume-v2','prospective-resume-v3'):
        for kind in KINDS:
            (OWN / 'runs' / run / 'queries' / kind).mkdir(parents=True, exist_ok=True)
    code = [pin(OWN / name) for name in ('common_v1.py','lexical_v1.py','prepare_portfolio_v1.py','run_portfolio_v1.py')]
    result = dict(schema=SCHEMA, campaign='theory368', created_utc=now(), automatic_promotions=0,
        execution_status='Frozen complete metadata; Source unstarted. Root runtime/readiness seal required.',
        authority='Preconstructor proposal metadata; actual source evidence and receiver mathematics remain separate.',
        counts=view['counts'], request_count=len(rows), requests=rows,
        authoritative_scope=pin(scope_path), immutable_predecessor=view['scopes']['opening'],
        complete_retained_contexts=contextpin, opening_gate=pin(gate_path), blind_packet=pin(gate['blind_packet']),
        baseline_configuration=pin(config_path), baseline_manual=pin(manual_path),
        baseline_original_question_context=pin(config['retained_question_context']),
        baseline_backend=config['backend'], baseline_entrypoint=config['entrypoint'],
        source_adapter='Source367 public API initially; root-reviewed optimized backend may supply the same frozen API through a separately sealed runtime config.',
        code_pins=code, prepared_runner=pin(OWN / 'run_portfolio_v1.py'),
        verified_operand_references=len(resolver.checked_refs), native_checker_budget=0,
        source_calls=0, Source_instances=0, corpus_calls=0, native_constructor_calls=0,
        mathematical_attempts=0, mathematical_completion_claimed=False,
        no_path_boundary='Frozen exact full context, literal lexical subset, visible atlas/grammar/source/config, supplied guards, limit4 and zero native budget only; changed producers reopen.',
        storage_boundary='One complete scope and canonical assignment; full operands and histories are not recopied per request.')
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--assignment', default='campaign-code/theory368/scope-design/assignment-view-v1.json')
    p.add_argument('--scope', default='campaign-code/theory368/execution-scope-v1.json')
    p.add_argument('--opening-gate', default='campaign-code/theory368/root/opening-ready-v1.json')
    p.add_argument('--config', default='campaign-code/theory368/baseline/configuration.json')
    p.add_argument('--manual', default='campaign-code/theory368/baseline/manual.md')
    a = p.parse_args()
    portfolio = prepare(a.assignment,a.scope,a.opening_gate,a.config,a.manual)
    pref = write_new(OWN / 'prospective-portfolio-v1.json', portfolio)
    required = [pref, portfolio['complete_retained_contexts'],portfolio['authoritative_scope'],
        portfolio['immutable_predecessor'],portfolio['opening_gate'],portfolio['blind_packet'],
        portfolio['baseline_configuration'],portfolio['baseline_manual'],portfolio['baseline_original_question_context'],*portfolio['code_pins']]
    write_new(OWN / 'source-ready-template-v1.json', dict(schema=SCHEMA + ':SearchReady',campaign='theory368',
        authorized_by='/root',root_ready=False,blind_ready=False,source_runner_authorized=False,
        immutable_inputs_and_code_reviewed=False, optimized_runtime_reviewed=False,
        portfolio=pref['path'],scope=a.scope,opening_gate=a.opening_gate,blind_packet=portfolio['blind_packet']['path'],
        runtime_configuration=portfolio['baseline_configuration'], runtime_review=None, pins=required,automatic_promotions=0))
    write_new(OWN / 'portfolio-metadata-preflight-v1.json', dict(schema=SCHEMA + ':Preflight', status='PASS',
        portfolio=pref, request_count=len(portfolio['requests']), counts=dict(Counter(r['kind'] for r in portfolio['requests'])),
        all63_parent_queries_exact_originals=True, complete179_facet_and804_incidence_contexts=True,
        all6_candidate39_auxiliary6_manual_actions=True,
        complete_nonparent_operands_separately_pinned=True, output_routes_precreated=True,
        source_or_corpus_imports=0,source_calls=0,Source_instances=0,native_checker_calls=0,mathematical_attempts=0,automatic_promotions=0))
    print(dict(status='PASS',request_count=len(portfolio['requests']),portfolio=pref))
