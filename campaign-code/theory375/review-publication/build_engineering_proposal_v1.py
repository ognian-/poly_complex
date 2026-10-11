"""Resolve all frozen Theory375 coverage addresses; never admit mathematics.

Full contexts, historical namespaces and parent completion tests control this
proposal. Convenience projections are expressly not authority-bearing inputs.
"""
from pathlib import Path
import collections, csv, datetime, gzip, hashlib, json, runpy

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
P = 'campaign-code/theory375/'
issues, files, addresses, cache, pincache = [], {}, {}, {}, {}

def canonical(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode()

def local(p):
    p = Path(p)
    return p if p.is_absolute() else R / p

def name(p):
    p = local(p).resolve()
    try: return str(p.relative_to(R))
    except ValueError: return str(p)

def pin(p):
    q = local(p); s = q.stat()
    k = (str(q.resolve()), s.st_size, s.st_mtime_ns, s.st_ctime_ns)
    if k not in pincache:
        h = hashlib.sha256()
        with q.open('rb') as f:
            for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
        pincache[k] = dict(path=name(p), bytes=s.st_size, sha256=h.hexdigest())
    return pincache[k]

def read(p):
    q = local(p); k = str(q.resolve())
    if k not in cache:
        with (gzip.open(q, 'rt') if q.suffix == '.gz' else q.open()) as f:
            cache[k] = json.load(f)
    return cache[k]

def check_file(x, origin):
    if not isinstance(x, dict) or not {'path', 'sha256'} <= x.keys(): return
    k = (name(x['path']), x['sha256'], x.get('bytes'))
    if k in files: return
    try:
        actual = pin(x['path'])
        ok = actual['sha256'] == x['sha256'] and (
            'bytes' not in x or actual['bytes'] == x['bytes'])
        files[k] = dict(expected=x, actual=actual, status='PASS' if ok else 'FAIL', origin=origin)
        if not ok: issues.append(dict(kind='pin-mismatch', expected=x, actual=actual, origin=origin))
    except Exception as e:
        files[k] = dict(expected=x, status='FAIL', origin=origin, error=str(e))
        issues.append(dict(kind='missing-pin', expected=x, origin=origin, error=str(e)))

def filewalk(v, origin):
    if isinstance(v, dict):
        check_file(v, origin)
        for k, x in v.items(): filewalk(x, origin + '/' + k)
    elif isinstance(v, list):
        for i, x in enumerate(v): filewalk(x, origin + '/' + str(i))

def pointer(v, p):
    for k in p.split('/')[1:] if p else []:
        k = k.replace('~1', '/').replace('~0', '~')
        v = v[int(k)] if isinstance(v, list) else v[k]
    return v

def direct(x, docs):
    return dict(x, manifest=docs[x['document']])

def address(x, docs, origin, override=None):
    doc = override or x.get('manifest') or x.get('document_pin') or docs.get(x.get('document'))
    if doc is None: raise ValueError(('unowned-document-namespace', origin, x))
    check_file(doc, origin)
    value = pointer(read(doc['path']), x['json_pointer']); raw = canonical(value)
    key = (name(doc['path']), x['json_pointer'], x.get('canonical_sha256'), x.get('canonical_bytes'))
    if key not in addresses:
        ok = ('canonical_sha256' not in x or hashlib.sha256(raw).hexdigest() == x['canonical_sha256']) and ('canonical_bytes' not in x or len(raw) == x['canonical_bytes'])
        addresses[key] = dict(document=doc, json_pointer=x['json_pointer'],
                              canonical_sha256=hashlib.sha256(raw).hexdigest(),
                              canonical_bytes=len(raw), status='PASS' if ok else 'FAIL', origin=origin)
        if not ok: issues.append(dict(kind='address-mismatch', expected=x, actual=addresses[key]))
    return value

def ref(path, p):
    raw = canonical(pointer(read(path), p))
    return dict(manifest=pin(path), json_pointer=p, canonical_sha256=hashlib.sha256(raw).hexdigest(), canonical_bytes=len(raw), full_record_preserved=True)

def literals(v, predicate, path=''):
    result = []
    if isinstance(v, dict):
        for k, x in v.items():
            p = path + '/' + k.replace('~', '~0').replace('/', '~1')
            if predicate(k):
                result.append(dict(json_pointer=p, literal_value=x, nonnull=x is not None))
            result.extend(literals(x, predicate, p))
    elif isinstance(v, list):
        for i, x in enumerate(v): result.extend(literals(x, predicate, path + '/' + str(i)))
    return result

def save(n, v):
    raw = json.dumps(v, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False).encode() + b'\n'
    assert len(raw) < 100_000_000, (n, len(raw))
    f = D / n
    if f.exists(): assert f.read_bytes() == raw, n
    else: f.write_bytes(raw)
    return pin(f)

M = runpy.run_path(str(R / (P + 'continuity-prep/read_inventory_v1.py')))
adapter = M['Adapter']()
inventory_path = P + 'continuity-prep/generated/operative-inventory-v1.json'
inventory = read(inventory_path); docs = inventory['documents']
contexts = read(inventory['context_occurrences']['path'])['contexts']
actions_path = inventory['literal_source_actions']['path']
actions = read(actions_path)['source_actions']
parents = {r['commitment_id']: r for r in inventory['parent_records']}
incidences = {(r['commitment_id'], r['facet_id']): (i, r) for i, r in enumerate(inventory['incidences'])}
crosswalk = read(P + 'continuity-prep/generated/assignment-crosswalk-v1.json')['crosswalk']
owners = {r['commitment_id']: r['primary_lane'] for r in crosswalk}
sealed_paths = [P + lane + '/' + n for lane in ['analytic', 'geometry', 'integral-history'] for n in ['advisory-v1.json', 'seal-v1.json']]
for p in sealed_paths: filewalk(read(p), p)
filewalk(read(P + 'continuity-prep/generated/bundle-v1.json'), 'opening-bundle')
for i, c in enumerate(contexts): address(c, docs, 'history/' + str(i))
parent_payloads = {cid: address(r['question_record'], docs, 'parent/' + cid) for cid, r in parents.items()}
for i, a in enumerate(actions):
    value = address(a['full_action_ref'], docs, 'action/' + str(i))
    assert value == a['literal_action'], ('literal-action-copy', i)

specs = {
    'analytic': ('analytic/receiver-passes-v1.json.gz', 'receivers', 'analytic/facet-role-passes-v1.json', 'facets', 'analytic/parent-passes-current-freeze-v1.json', 'parents', 'analytic/source-passes-current-freeze-v1.json', 'source_passes', 'analytic/facet-role-plans-v1.tsv'),
    'geometry': ('geometry/575-complete-literal-binding-passes-v1.json.gz', 'bindings', 'geometry/193-individually-authored-facet-tests-v1.json', 'facets', 'geometry/16-complete-primary-parent-passes-v1.json', 'parents', 'geometry/12-complete-literal-GLOBAL-action-passes-v1.json', 'actions', 'geometry/authored-facet-tests-v1.tsv'),
    'integral-history': ('integral-history/all716-literal-binding-investigations-v1.json.gz', 'rows', 'integral-history/all245-authored-facet-investigations-v1.json', None, 'integral-history/all30-original-parent-investigations-v1.json', None, 'integral-history/all22-literal-action-investigations-v1.json.gz', None, 'integral-history/authored-facet-passes-v1.tsv'),
}
qualifications = {
    'analytic': [P + 'analytic/phase-and-source-authority-v1.json', P + 'analytic/afterfeedback-v1-timing-qualification.json'],
    'geometry': [],
    'integral-history': [P + 'integral-history/authority-qualifications-v1.md'],
}
rows, parent_rows, action_rows, lane_counts, tables, nulls = [], [], [], {}, {}, []
for lane, spec in specs.items():
    bp, bk, fp, fk, pp, pk, sp, sk, tp = spec
    bp, fp, pp, sp, tp = [P + x for x in [bp, fp, pp, sp, tp]]
    br = read(bp)[bk]; fr = read(fp)[fk] if fk else read(fp)
    pr = read(pp)[pk] if pk else read(pp); sr = read(sp)[sk] if sk else read(sp)
    facets = {f['facet_id']: (i, f) for i, f in enumerate(fr)}
    assert len(facets) == len(fr)
    with local(tp).open(newline='') as f: table = list(csv.reader(f, delimiter='\t'))
    if lane != 'geometry': table = table[1:]
    assert len(table) == len(fr)
    for i, (t, f) in enumerate(zip(table, fr)):
        if lane == 'analytic': assert t[0] == f['facet_id'] and t[2] == f['NEW_exact_or_prospective_probe']
        elif lane == 'geometry': assert int(t[0]) == i and t[2] == f['authored_new_receiver_test']
        else: assert int(t[0]) == i + 1 and t[1] == f['authored_new375_receiver_test']
    tables[lane] = dict(table=pin(tp), full_authored_record=pin(fp), authored_rows=len(fr), literal_rows_matched=True, mathematical_coverage_inferred=False)
    parent_map = {}
    for i, p in enumerate(pr):
        cid = p['commitment_id']; assert owners[cid] == lane
        q = parent_payloads[cid]
        assert p['question'] == q['question'] and p['completion_test'] == q['completion_test'], ('parent-literal-loss', lane, cid)
        item = dict(commitment_id=cid, lane=lane, root_adjudicated=False,
                    evidence=ref(pp, ('/' + pk if pk else '') + '/' + str(i)),
                    full_original_parent_ref=direct(parents[cid]['question_record'], docs),
                    original_completion_test=q['completion_test'], full_parent_closed=False)
        parent_map[cid] = item; parent_rows.append(item)
    action_map = collections.defaultdict(list)
    for i, a in enumerate(sr):
        ordinal = a['global_source_inventory_index'] if lane == 'analytic' else a['inventory_ordinal']
        original = actions[ordinal]
        full = a['full_literal_original_action'] if lane == 'analytic' else a['full_literal_action'] if lane == 'geometry' else None
        if full is not None:
            assert full == original, ('literal-action-loss', lane, ordinal)
            cid = full['commitment_id']
        else:
            cid = a['commitment_id']
            assert a['literal_native_source_action'] == original['literal_action']['full_root_retained_source_action']['action'], ('literal-integral-action-loss', ordinal)
        assert cid == original['commitment_id'] and owners[cid] == lane
        item = dict(global_source_inventory_index=ordinal, commitment_id=cid, lane=lane,
                    root_adjudicated=False, evidence=ref(sp, ('/' + sk if sk else '') + '/' + str(i)),
                    original_literal_action_ref=direct(original['full_action_ref'], docs),
                    original_literal_action_index_ref=ref(actions_path, '/source_actions/' + str(ordinal)),
                    original_action_closed=False, source_theorem_imported=False,
                    authority='ENGINEERING-ADDRESS-ONLY; ROOT EXACT-SOURCE PERTINENCE REQUIRED')
        action_rows.append(item); action_map[cid].append(item)
    lane_contexts = 0
    for i, b in enumerate(br):
        cid, fid = (b['binding']['commitment_id'], b['binding']['facet_id']) if lane == 'analytic' else (b['commitment_id'], b['facet_id'])
        index, original = incidences[cid, fid]
        assert original['operative_assignment_required'] and not original['completed_local_input_only'] and owners[cid] == lane
        expected_refs = [contexts[j] for j in original['context_indices']]
        got_refs = [r['paired_reference'] for r in b['complete_history_refs']] if lane == 'geometry' else b['all_context_refs']
        strip = lambda r: {k: v for k, v in r.items() if k not in ['document_pin', 'manifest']}
        assert [strip(x) for x in got_refs] == expected_refs, ('all-history-order-loss', lane, i)
        current = address(expected_refs[-1], docs, f'{lane}/{i}/current')
        registered = address(expected_refs[0], docs, f'{lane}/{i}/original-registered')
        operative, chain = adapter.reader.original_operative(original, docs)
        assert b['original_operative_reconstruction_chain'] == chain, ('historical-chain-change', lane, i)
        got_operative = b['literal_original_operative_row'] if lane == 'analytic' else b['original_operative_row']
        assert got_operative == operative, ('operative-payload-loss', lane, i)
        if lane == 'analytic':
            payload = address(b['full_original_and_current_receiver'], docs, f'{lane}/{i}/complete-input')
            assert payload['current_context'] == current and payload['original_registered_context'] == registered
        else: assert b['current_context'] == current
        for j, hop in enumerate(chain):
            address(hop.get('full_row_ref', hop.get('full_registered_context_ref')), docs, f'{lane}/{i}/historical-hop/{j}', override=hop['document_pin'])
        fi, f = facets[fid]
        current_guards = literals(current, lambda k: 'guard' in k.lower())
        registered_guards = literals(registered, lambda k: 'guard' in k.lower())
        current_completions = literals(current, lambda k: 'completion_test' in k.lower())
        for field in ['literal_current_guards', 'original_completion_test', 'current_guards', 'literal_original_completion_test']:
            source = b if field in b else f
            if field in source and source[field] is None:
                nulls.append(dict(lane=lane, commitment_id=cid, facet_id=fid, field=field,
                                  noncontrolling_projection=True,
                                  replacement='Full current-context guard/completion path values and literal original parent completion test.'))
        probe = f['NEW_exact_or_prospective_probe'] if lane == 'analytic' else f['authored_new_receiver_test'] if lane == 'geometry' else f['authored_new375_receiver_test']
        item = dict(commitment_id=cid, facet_id=fid, lane=lane, root_adjudicated=False,
                    automatic_promotions=0, engineering_status='RESOLVED-FROZEN-INPUTS-PENDING-ROOT-MATHEMATICAL-ADJUDICATION',
                    original_parent_closed=False, pass_ref=ref(bp, '/' + bk + '/' + str(i)),
                    individually_authored_facet_ref=ref(fp, ('/' + fk if fk else '') + '/' + str(fi)),
                    inventory_binding_ref=ref(inventory_path, '/incidences/' + str(index)),
                    full_original_parent_ref=direct(parents[cid]['question_record'], docs),
                    original_completion_test=parent_payloads[cid]['completion_test'],
                    all_full_original_context_refs=[direct(r, docs) for r in expected_refs],
                    full_current_context_ref=direct(expected_refs[-1], docs),
                    full_original_registered_context_ref=direct(expected_refs[0], docs),
                    original_operative_reconstruction_chain=chain,
                    parent_pass_ref=parent_map[cid]['evidence'],
                    source_action_pass_refs=[a['evidence'] for a in action_map[cid]],
                    controlling_qualification_refs=[pin(p) for p in qualifications[lane]],
                    retained_guard_and_operand_authority='The complete original/current contexts and each historical hop own their document namespace. Null convenience projections are not inputs. All literal guard keys and completion tests remain controlling.',
                    literal_current_guard_paths=current_guards,
                    literal_original_registered_guard_paths=registered_guards,
                    literal_original_operative_guards=operative['guards'],
                    literal_current_completion_paths=current_completions,
                    mathematical_source_evidence=dict(authored_receiver_probe=probe,
                        full_source_and_probe_record=ref(bp, '/' + bk + '/' + str(i)),
                        source_action_records=[a['evidence'] for a in action_map[cid]],
                        source_theorem_imported=False, automatic_promotions=0))
        # Preserve the advisory-specific mathematical prose rather than substituting
        # an engineering count or category for the actual new investigation.
        if lane == 'analytic':
            item['mathematical_source_evidence'].update({k: v for k, v in b.items() if k.startswith('NEW_')})
        elif lane == 'geometry':
            item['mathematical_source_evidence'].update(question_proposal_probe_feedback=b['question_proposal_probe_feedback'], authored_binding_probe=b['new_literal_receiver_pass'], source_profile_ref=f['source_profile_ref'], new_probe_evidence=f['new_probe_evidence'])
        else:
            item['mathematical_source_evidence'].update(authored_facet_probe=b['authored_new375_facet_test'], authored_parent_context_test=b['authored_new375_original_parent_test'], exact_source_roles=b['prospective_exact_source_roles'], complete_source_proposal_ref=b['complete_source_proposal_ref'], root_current_metadata_facet_query=b['current_metadata_facet_full_pool'], root_current_metadata_parent_query=b['current_metadata_parent_full_pool'])
        rows.append(item); lane_contexts += len(expected_refs)
    lane_counts[lane] = dict(bindings=len(br), authored_facets=len(fr), parents=len(pr), global_literal_actions=len(sr), operative_context_occurrences=lane_contexts)

expected = {k for k, (_, r) in incidences.items() if r['operative_assignment_required']}
actual = {(r['commitment_id'], r['facet_id']) for r in rows}
assert len(rows) == len(actual) == 2144 and actual == expected
assert len({f for c, f in actual}) == 516
assert len(parent_rows) == len({r['commitment_id'] for r in parent_rows}) == 63
assert len(action_rows) == len({r['global_source_inventory_index'] for r in action_rows}) == 46
assert {r['global_source_inventory_index'] for r in action_rows} == set(range(46))
assert sum(t['authored_rows'] for t in tables.values()) == 666
completed = []
for (cid, fid), (i, original) in incidences.items():
    if original['completed_local_input_only']:
        completed.append(dict(commitment_id=cid, facet_id=fid, completed_local_input_only=True, root_adjudicated=False,
                              inventory_binding_ref=ref(inventory_path, '/incidences/' + str(i)),
                              all_full_original_context_refs=[direct(contexts[j], docs) for j in original['context_indices']],
                              broad_original_parent_pending=True))
assert len(completed) == 10
assert sum(len(r['all_full_original_context_refs']) for r in rows + completed) == 5077
loaded = adapter.verify()
metadata = read(P + 'root/metadata/receipt.json')
assert metadata['completed'] == metadata['parents'] + metadata['facets'] == 579
assert metadata['logical_incidences'] == 2144 and metadata['Source_instances'] == 0
assert metadata['initial_complete_index_digest'] == metadata['final_complete_index_digest']
filewalk(metadata, 'root-current-metadata')
sources = {
    'analytic_before': pin(P + 'analytic/initial-source-portfolio-freeze-v1.json'),
    'analytic_phase_boundary': pin(P + 'analytic/phase-and-source-authority-v1.json'),
    'analytic_final_after': pin(P + 'analytic/afterfeedback-search-v2.json.gz'),
    'analytic_historical_v1_qualified': pin(P + 'analytic/afterfeedback-v1-timing-qualification.json'),
    'geometry_before': pin(P + 'geometry/before-constructor-seal-v1.json'),
    'geometry_after': pin(P + 'geometry/after-feedback-source-search-and-primary-reads-v1.json.gz'),
    'integral_before': pin(P + 'integral-history/source-first-receipt-v1.json'),
    'integral_after': pin(P + 'integral-history/after-feedback-search-receipt-v1.json'),
    'integral_changed_binding_followup': pin(P + 'integral-history/postchanged-producer-literal-binding-review-v1.json.gz'),
    'analytic_changed_floor_followup': pin(P + 'analytic/all-positive-floor-receiver-feedback-v1.json'),
    'analytic_changed_power_followup': pin(P + 'analytic/cross-line-native-power-feedback-v1.json'),
    'root_affine_changed_followup': pin(P + 'root/affine-native-grid-after-feedback-search-v1.json'),
    'root_fixed_puncture_changed_followup': pin(P + 'root/fixed-puncture-invariant-law-after-feedback-search-v1.json'),
}
for k, v in sources.items(): check_file(v, 'phase/' + k)
proposal = save('coverage-proposal-v1.json', dict(schema='Theory375EngineeringCoverageProposal-v1',
    authority='ENGINEERING ONLY. Exact literal addresses and authored passages do not establish mathematics, source applicability or parent completion. Root alone adjudicates.',
    root_adjudicated=False, automatic_promotions=0, bindings=2144, operative_facets=516, parents=63,
    source_actions=46, all_historical_context_occurrences=5077, completed_local_input_bindings=10,
    lane_counts=lane_counts, rows=rows, parent_rows=parent_rows, source_action_rows=action_rows,
    completed_local_input_rows=completed, authored_tables=tables,
    source_phase_refs=sources, prospective_metadata=pin(P + 'root/metadata/receipt.json'),
    namespace_rule='Every historical reference is resolved under its sibling document_pin; no current-namespace substitution.',
    projection_rule='Full guard/completion literals and parent tests control; null convenience projections are non-controlling.',
    source_theorem_imports_inferred=0, original_parents_closed=0, new_native_ports_inferred=0))
null_report = save('null-convenience-projection-qualification-v1.json', dict(schema='Theory375ConvenienceProjectionQualification-v1',
    root_adjudicated=False, discarded_guard_values=0, null_projection_rows=nulls,
    resolution='Each proposal binding includes full current-context ref, all recursively named literal guard and completion values, exact original operative guards, full original contexts and actual literal parent completion test. No null was treated as absence of a guard or completion test. Sealed author bytes are unchanged.',
    automatic_promotions=0))
largest = sorted([dict(path=str(p.relative_to(R)), bytes=p.stat().st_size) for p in (R / P).rglob('*') if p.is_file()], key=lambda x: x['bytes'], reverse=True)
oversized = [v for v in largest if v['bytes'] >= 100_000_000]
if oversized: issues.append(dict(kind='artifact-too-large', artifacts=oversized))
verification = save('engineering-verification-v1.json', dict(schema='Theory375EngineeringVerification-v1',
    status='PASS' if not issues else 'FAIL', root_adjudicated=False, automatic_promotions=0,
    input_seals=[pin(p) for p in sealed_paths], file_pin_checks=list(files.values()),
    canonical_address_checks=list(addresses.values()), issues=issues,
    lane_counts=lane_counts, complete_context_occurrences=5077, operative_contexts=5067,
    completed_local_inputs=10, verified_inventory_documents=loaded,
    scope_digest=pin(P + 'execution-scope-v1.json'), proposal=proposal,
    null_convenience_projection_qualification=null_report,
    individual_campaign_file_limit_bytes=100_000_000, files_scanned=len(largest), oversized=oversized,
    largest_files=largest[:12], mathematical_substantive_coverage_claimed=False))
print(json.dumps(dict(status='PASS-ENGINEERING-ONLY' if not issues else 'FAIL', proposal=proposal,
    verification=verification, file_pins=len(files), canonical_addresses=len(addresses),
    lane_counts=lane_counts, issues=len(issues), null_projection_occurrences=len(nulls)), sort_keys=True))
