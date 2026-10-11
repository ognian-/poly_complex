"""Conserve all Theory376 addresses and actual advisory passages, without promotion.

The three lanes intentionally use different record schemas. Literal contexts
are compared with the pinned opening inventory; semantic projections and byte
exposure remain separate from both literal data and mathematical authority.
"""
import collections, hashlib, json, runpy
from audit_support_v1 import *

P = PREFIX
adapter = runpy.run_path(str(ROOT / (P + 'continuity-prep/read_inventory_v1.py')))['Adapter']()
inventory_path = P + 'continuity-prep/generated/operative-inventory-v1.json'
inventory = read(inventory_path); docs = inventory['documents']
contexts = adapter.contexts; actions = adapter.actions
parents = adapter.parents
entries = {(r['commitment_id'], r['facet_id']): (i, r)
           for i, r in enumerate(inventory['incidences'])}
guard_path = P + 'root/prospective-guard-context-index-v1.json'
guards = read(guard_path)
guard_rows = { (r['commitment_id'], r['facet_id']): (kind, i, r)
              for kind in ['bindings', 'completed_input_bindings']
              for i, r in enumerate(guards[kind]) }
parent_payloads = {cid: address(p['question_record'], docs) for cid, p in parents.items()}
assert len(parent_payloads) == 63
for c in contexts: address(c, docs)
for a in actions: assert address(a['full_action_ref'], docs) == a['literal_action']

sealed_paths = [P + lane + '/' + name
                for lane in ['analytic', 'geometry', 'integral-history']
                for name in ['advisory-v1.json', 'seal-v2.json' if lane == 'geometry' else 'seal-v1.json']]
for p in sealed_paths: walk_pins(read(p))
walk_pins(read(P + 'continuity-prep/generated/bundle-v1.json'))

specs = {
 'geometry': ('609-literal-binding-passes-v1.json.gz', 'bindings', '205-authored-facet-passes-v1.json', 'facets',
              '16-primary-parent-passes-v1.json', 'parents', '12-literal-GLOBAL-source-action-passes-v1.json', 'actions'),
 'integral-history': ('all734-literal-binding-investigations-v1.json.gz', 'rows', 'all250-facet-investigations-v1.json', '',
                      'all30-original-parent-investigations-v1.json', '', 'all22-literal-action-investigations-v1.json.gz', ''),
 'analytic': ('binding-passes-v1.json.gz', 'bindings', 'facet-passes-v1.json', '',
              'parent-passes-v1.json', '', 'source-action-passes-v1.json', ''),
}
rows, parent_rows, action_rows, nulls, lane_counts, samples = [], [], [], [], {}, []
all_alias_keys = set()

def seq(path, key):
    x = read(path)
    return x[key] if key else x

def ptr(key, i): return ('/' + key if key else '') + '/' + str(i)

def root_queries(cid, fid=None):
    return {kind: {what: pin(P + 'root/' + kind + '/queries/' + what + '/' + ident + '.json.gz')
                   for what, ident in [('parent', cid)] + ([('facet', fid)] if fid else [])}
            for kind in ['metadata', 'written-proposals']}

for lane, spec in specs.items():
    bp, bk, fp, fk, pp, pk, sp, sk = spec
    bp, fp, pp, sp = [P + lane + '/' + p for p in [bp, fp, pp, sp]]
    br, fr, pr, sr = seq(bp, bk), seq(fp, fk), seq(pp, pk), seq(sp, sk)
    assignment = adapter.assignment(lane)
    assert {r['commitment_id'] for r in pr} == set(assignment['primary_parent_ids'])
    assert len(fr) == len({r['facet_id'] for r in fr})
    facet_map = {r['facet_id']: (i, r) for i, r in enumerate(fr)}
    parent_map = {}
    for i, p in enumerate(pr):
        cid = p['commitment_id']; old = parent_payloads[cid]
        for literal, analytic_key in [('question', 'literal_question'), ('completion_test', 'literal_completion_test'), ('next_action', 'literal_next_action')]:
            assert p[analytic_key if lane == 'analytic' else literal] == old[literal], ('parent-literal-loss', lane, cid, literal)
        out = dict(commitment_id=cid, lane=lane, root_adjudicated=False,
                   evidence=ref(pp, ptr(pk, i)), full_original_parent_ref=direct(parents[cid]['question_record'], docs),
                   original_completion_test=old['completion_test'], full_parent_closed=False,
                   actual_current_queries=root_queries(cid))
        parent_map[cid] = out; parent_rows.append(out)
    action_map = collections.defaultdict(list)
    for i, a in enumerate(sr):
        ordinal = a[{'geometry':'GLOBAL_ordinal', 'integral-history':'inventory_ordinal', 'analytic':'global_inventory_ordinal'}[lane]]
        old = actions[ordinal]; cid = old['commitment_id']
        if lane == 'geometry':
            copied = dict(a['full_literal_action']); copied.pop('inventory_ordinal', None)
            assert copied == old, ('literal-action-loss', lane, ordinal)
        elif lane == 'analytic':
            copied = dict(a['literal_action_full']); copied.pop('inventory_ordinal', None)
            assert copied == old, ('literal-action-loss', lane, ordinal)
        else:
            assert a['literal_native_source_action'] == old['literal_action']['full_root_retained_source_action']['action']
        assert ordinal in assignment['owned_source_action_indices']
        out = dict(global_source_inventory_index=ordinal, commitment_id=cid, lane=lane,
                   root_adjudicated=False, evidence=ref(sp, ptr(sk, i)),
                   original_literal_action_ref=direct(old['full_action_ref'], docs),
                   original_action_closed=False, source_theorem_imported=False,
                   authority='Authored source investigation and read spans are advisory; exact applicability requires root adjudication.')
        action_rows.append(out); action_map[cid].append(out['evidence'])
    if lane == 'geometry':
        history = read(read(bp)['history']['path'])['contexts']
        full_inputs = None
    else:
        ip = P + lane + '/inventory-full-v1.json.gz'
        full_inputs = read(ip)['incidences']
        assert len(full_inputs) == len(br)
    lane_contexts = 0
    for i, b in enumerate(br):
        cid, fid = b['commitment_id'], b['facet_id']; index, old = entries[cid, fid]
        assert old['operative_assignment_required'] and index in assignment['owned_incidence_indices']
        expected_refs = [contexts[j] for j in old['context_indices']]
        expected_contexts = [address(r, docs) for r in expected_refs]
        original, chain = adapter.reader.original_operative(old, docs)
        if lane == 'geometry':
            got = [history[j] for j in b['complete_history_indices']]
            assert [r['original_reference'] for r in got] == expected_refs, ('history-order', lane, i)
            assert [r['full_resolved_payload'] for r in got] == expected_contexts, ('history-payload', lane, i)
            assert b['current_context'] == expected_contexts[-1]
            assert b['original_operative_row'] == original
        else:
            full = full_inputs[i]
            assert (full['commitment_id'], full['facet_id']) == (cid, fid)
            assert full['all_context_refs'] == expected_refs, ('history-order', lane, i)
            assert full['complete_context_occurrences'] == expected_contexts, ('history-payload', lane, i)
            assert full['original_operative_row'] == original
            assert full['original_operative_reconstruction_chain'] == chain
            if lane == 'analytic':
                assert b['complete_context_refs'] == expected_refs
                assert b['literal_current_context'] == expected_contexts[-1]
                assert b['literal_original_operative_row'] == original
            else:
                assert [r['original_ref'] for r in b['full_context_occurrences']] == expected_refs
                assert address(b['original_operative_row_ref'], ascii_encoding=True) == original
                for occurrence, literal in zip(b['full_context_occurrences'], expected_contexts):
                    assert address(occurrence['local_payload_ref']) == literal
        for hop in chain:
            address(hop.get('full_row_ref', hop.get('full_registered_context_ref')), override=hop['document_pin'])
        gkind, gi, g = guard_rows[cid, fid]
        assert g['all_historical_context_refs'] == expected_refs and g['original_operative_row'] == original
        assert g['original_operative_reconstruction_chain'] == chain
        for alias in g['all_observed_guard_alias_refs']:
            literal = address(alias, guards['documents']); all_alias_keys.add(alias['key'])
            assert (literal is None) == alias['literal_null']
            if literal is None:
                nulls.append(dict(commitment_id=cid, facet_id=fid, lane=lane,
                                  literal_guard_alias=direct(alias, guards['documents']),
                                  full_contexts_control=True, original_guard_values_erased=False))
        fi, f = facet_map[fid]
        if lane == 'geometry':
            evidence = dict(authored_receiver_probe=f['authored_prospective_test'],
                            receiver_specific_feedback=b['parent_specific_feedback'],
                            question_proposal_probe_feedback=b['question_proposal_probe_feedback'],
                            exact_source_profile_ref=ref(fp, ptr(fk, fi) + '/source_mechanism_profile'),
                            literal_source_query=b['literal_binding_query_ref'], written_query=b['written_query_ref'],
                            actual_new_evidence=f['new_evidence'])
        elif lane == 'integral-history':
            evidence = dict(authored_receiver_probe=b['new376_facet_mathematical_investigation'],
                            receiver_specific_feedback=b['new376_original_parent_investigation'],
                            exact_source_investigation_ref=ref(bp, ptr(bk, i) + '/exact_source_investigation'),
                            actual_new_evidence=b['changed_producer_evidence'],
                            later_prescribed_matrix_feedback=b['later_prescribed_matrix_feedback'])
        else:
            evidence = dict(authored_receiver_probe=b['new_construction_or_source_mechanism_probe'],
                            receiver_specific_feedback=b['individual_parent_receiver_comparison'],
                            exact_missing_input=b['exact_missing_original_input_preserved'],
                            actual_candidate_exposure=b['current_complete_candidate_exposure_ref'],
                            reopening=b['reopening'])
        assert evidence['authored_receiver_probe'] and evidence['receiver_specific_feedback']
        out = dict(commitment_id=cid, facet_id=fid, lane=lane, root_adjudicated=False,
                   automatic_promotions=0, original_parent_closed=False,
                   engineering_status='LITERAL-INPUTS-AND-AUTHORED-EVIDENCE-RESOLVED; ROOT-MATHEMATICS-PENDING',
                   pass_ref=ref(bp, ptr(bk, i)), individually_authored_facet_ref=ref(fp, ptr(fk, fi)),
                   inventory_binding_ref=ref(inventory_path, '/incidences/' + str(index)),
                   full_original_parent_ref=direct(parents[cid]['question_record'], docs),
                   original_completion_test=parent_payloads[cid]['completion_test'],
                   all_full_original_context_refs=[direct(r, docs) for r in expected_refs],
                   full_current_context_ref=direct(expected_refs[-1], docs),
                   full_original_registered_context_ref=direct(expected_refs[0], docs),
                   original_operative_reconstruction_chain=chain,
                   complete_literal_guards_and_aliases_ref=ref(guard_path, '/' + gkind + '/' + str(gi)),
                   literal_original_operative_guards=original['guards'],
                   parent_pass_ref=parent_map[cid]['evidence'], source_action_pass_refs=action_map[cid],
                   actual_current_queries=root_queries(cid, fid), mathematical_source_evidence=evidence)
        rows.append(out); lane_contexts += len(expected_refs)
        if i in [0, len(br)//2, len(br)-1]:
            samples.append(dict(lane=lane, commitment_id=cid, facet_id=fid, pass_ref=out['pass_ref'],
                                authored_probe=evidence['authored_receiver_probe'],
                                receiver_feedback=evidence['receiver_specific_feedback'],
                                original_completion_test=out['original_completion_test'],
                                original_parent_closed=False,
                                qualification='Read for addressability, actual mathematical text, guards and residual scope; no proof or source-applicability certification.'))
    lane_counts[lane] = dict(bindings=len(br), authored_facets=len(fr), parents=len(pr),
                             global_literal_actions=len(sr), operative_context_occurrences=lane_contexts)
    print(json.dumps(dict(lane=lane, counts=lane_counts[lane], status='ENGINEERING-CHECKED')), flush=True)

expected = {k for k, (_, e) in entries.items() if e['operative_assignment_required']}
assert len(rows) == len({(r['commitment_id'], r['facet_id']) for r in rows}) == 2259
assert {(r['commitment_id'], r['facet_id']) for r in rows} == expected
assert len({r['facet_id'] for r in rows}) == 554
assert len(parent_rows) == len({r['commitment_id'] for r in parent_rows}) == 63
assert len(action_rows) == 46 and {r['global_source_inventory_index'] for r in action_rows} == set(range(46))
completed = [dict(commitment_id=cid, facet_id=fid, completed_local_input_only=True,
                  inventory_binding_ref=ref(inventory_path, '/incidences/' + str(i)),
                  all_full_original_context_refs=[direct(contexts[j], docs) for j in e['context_indices']],
                  broad_original_parent_pending=True, root_adjudicated=False)
             for (cid, fid), (i, e) in entries.items() if e['completed_local_input_only']]
assert len(completed) == 36
assert sum(len(r['all_full_original_context_refs']) for r in rows + completed) == 5218
metadata = read(P + 'root/metadata/receipt.json'); written = read(P + 'root/written-proposals/receipt-v1.json')
assert metadata['completed'] == metadata['parents'] + metadata['facets'] == 617
assert metadata['logical_incidences'] == 2259 and metadata['Source_instances'] == 0
assert metadata['initial_complete_index_digest'] == metadata['final_complete_index_digest']
assert written['request_count'] == len(written['requests']) == 617 and written['actual_public_queries'] == 619
assert written['status'] == 'PASS' and written['full_original_lexical_terms_preserved']
walk_pins(metadata); walk_pins(written)
loaded = adapter.verify()
proposal = save('coverage-proposal-v1.json', dict(schema='Theory376EngineeringCoverageProposal-v1',
    authority='ENGINEERING ONLY. Literal conservation and authored passage addressability do not establish mathematics, source applicability or parent completion. Root alone adjudicates.',
    root_adjudicated=False, automatic_promotions=0, bindings=2259, operative_facets=554,
    parents=63, source_actions=46, all_historical_context_occurrences=5218,
    completed_local_input_bindings=36, lane_counts=lane_counts, rows=rows,
    parent_rows=parent_rows, source_action_rows=action_rows, completed_local_input_rows=completed,
    input_seals=[pin(p) for p in sealed_paths],
    prospective_metadata=pin(P + 'root/metadata/receipt.json'),
    actual_written_proposals=pin(P + 'root/written-proposals/receipt-v1.json'),
    complete_literal_guard_index=pin(guard_path),
    namespace_rule='Every historical hop uses its own sibling document_pin; original/current literal contexts are unchanged.',
    projection_rule='Full literal contexts and original completion tests control. Semantic decoded hashes, null convenience aliases, byte exposure and family sharing do not establish proof.',
    shared_family_qualification='Geometry205 facet passes share16 source families; integral250 share20 families; analytic247 share declared probe families. These are scoped investigations, not independent proof counts.',
    source_theorem_imports_inferred=0, original_parents_closed=0, new_native_ports_inferred=0), compact=True)
qualification = save('null-and-projection-qualification-v1.json', dict(
    schema='Theory376LiteralProjectionQualification-v1', root_adjudicated=False, automatic_promotions=0,
    null_guard_alias_occurrences=nulls, all_observed_guard_alias_keys=sorted(all_alias_keys),
    erased_guard_values=0, mathematical_coverage_inferred=False,
    analytic_semantic_hash_qualification=read(P + 'analytic/advisory-v1.json')['context_hash_semantics'],
    integral_author_address_encoding='Integral original_operative_row_ref uses canonical JSON ensure_ascii=True; Adapter original_ref uses ensure_ascii=False. Both hashes are checked against the same literal payload without changing either original reference.',
    literal_original_and_current_contexts_compared=True))
sample_pin = save('authored-passage-samples-v1.json', dict(root_adjudicated=False,
    automatic_promotions=0, samples=samples, source_bytes_are_not_theorem_certificates=True))
verification = save('engineering-verification-v1.json', dict(schema='Theory376EngineeringVerification-v1',
    status='PASS-ENGINEERING-ONLY', root_adjudicated=False, automatic_promotions=0,
    proposal=proposal, projection_qualification=qualification, authored_passage_samples=sample_pin,
    file_pin_checks=list(FILE_CHECKS.values()), canonical_address_checks=list(ADDRESS_CHECKS.values()),
    lane_counts=lane_counts, context_occurrences=5218, completed_local_inputs=36,
    verified_inventory_documents=loaded, execution_scope=pin(P + 'execution-scope-v1.json'),
    mathematical_substantive_coverage_claimed=False), compact=True)
print(json.dumps(dict(status='PASS-ENGINEERING-ONLY', proposal=proposal,
                     verification=verification, file_pins=len(FILE_CHECKS),
                     canonical_addresses=len(ADDRESS_CHECKS), null_guard_aliases=len(nulls)), sort_keys=True))
