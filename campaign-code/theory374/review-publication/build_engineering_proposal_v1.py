"""Read sealed artifacts; produce engineering addresses, never research admission."""
from pathlib import Path
import csv, gzip, hashlib, json, collections, datetime

R = Path(__file__).resolve().parents[3]
D = R / 'campaign-code/theory374/review-publication'
P = 'campaign-code/theory374/'
issues, file_checks, address_checks, cache, pin_cache = [], {}, {}, {}, {}

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()

def local(p):
    q = Path(p)
    return q if q.is_absolute() else R / q

def normalized(p):
    q = local(p).resolve()
    try: return str(q.relative_to(R))
    except ValueError: return str(q)

def pin(p):
    q = local(p); st = q.stat(); key = (str(q.resolve()), st.st_size, st.st_mtime_ns)
    if key in pin_cache: return pin_cache[key]
    h = hashlib.sha256()
    with q.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
    result = dict(path=normalized(p), bytes=q.stat().st_size, sha256=h.hexdigest())
    pin_cache[key] = result
    return result

def read(p):
    q = local(p); k = str(q.resolve())
    if k not in cache:
        with (gzip.open(q, 'rt') if q.suffix == '.gz' else q.open()) as f: cache[k] = json.load(f)
    return cache[k]

def check_file(x, origin):
    if not isinstance(x, dict) or not {'path', 'sha256'} <= set(x): return
    k = (normalized(x['path']), x['sha256'], x.get('bytes'))
    if k in file_checks: return
    try:
        got = pin(x['path'])
        ok = got['sha256'] == x['sha256'] and ('bytes' not in x or got['bytes'] == x['bytes'])
        file_checks[k] = dict(expected=x, actual=got, status='PASS' if ok else 'FAIL', first_origin=origin)
        if not ok: issues.append(dict(kind='file-pin-mismatch', origin=origin, expected=x, actual=got))
    except Exception as e:
        file_checks[k] = dict(expected=x, status='FAIL', first_origin=origin, error=str(e))
        issues.append(dict(kind='unresolvable-file-pin', origin=origin, expected=x, error=str(e)))

def check_all_files(x, origin):
    if isinstance(x, dict):
        check_file(x, origin)
        for k, v in x.items(): check_all_files(v, origin + '/' + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): check_all_files(v, origin + '/' + str(i))

def pointer(d, p):
    for k in p.split('/')[1:]:
        k = k.replace('~1', '/').replace('~0', '~')
        d = d[int(k)] if isinstance(d, list) else d[k]
    return d

def ref(p, ptr):
    v = pointer(read(p), ptr); b = canonical(v)
    return dict(manifest=pin(p), json_pointer=ptr, canonical_sha256=hashlib.sha256(b).hexdigest(), canonical_bytes=len(b), full_record_preserved=True)

def check_address(x, docs, origin, override=None):
    if not isinstance(x, dict) or 'json_pointer' not in x: return None
    document = override or x.get('manifest') or docs.get(x.get('document', x.get('scope_key')))
    if not document:
        issues.append(dict(kind='unresolved-document-namespace', origin=origin, reference=x)); return
    check_file(document, origin)
    k = (normalized(document['path']), x['json_pointer'], x.get('canonical_sha256'), x.get('canonical_bytes'))
    if k not in address_checks:
        try:
            v = pointer(read(document['path']), x['json_pointer']); b = canonical(v)
            h = hashlib.sha256(b).hexdigest()
            ok = ('canonical_sha256' not in x or h == x['canonical_sha256']) and ('canonical_bytes' not in x or len(b) == x['canonical_bytes'])
            address_checks[k] = dict(document=document, json_pointer=x['json_pointer'], canonical_sha256=h, canonical_bytes=len(b), status='PASS' if ok else 'FAIL', first_origin=origin)
            if not ok: issues.append(dict(kind='canonical-address-mismatch', origin=origin, expected=x, actual=address_checks[k]))
        except Exception as e:
            address_checks[k] = dict(document=document, json_pointer=x['json_pointer'], status='FAIL', first_origin=origin, error=str(e))
            issues.append(dict(kind='unresolvable-canonical-address', origin=origin, expected=x, error=str(e)))
    return address_checks[k]

def direct_context(x, docs):
    return dict(x, manifest=docs[x['document']])

def save(name, obj):
    raw = (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    assert len(raw) < 100_000_000
    path = D / name
    if path.exists(): assert path.read_bytes() == raw, str(path)
    else: path.write_bytes(raw)
    return pin(path)

inventory_path = P + 'continuity-prep/generated/operative-inventory-v1.json'
inventory = read(inventory_path); docs = inventory['documents']; docs['opening'] = docs['opening_scope']
contexts_path = inventory['context_occurrences']['path']
contexts = read(contexts_path)['contexts']
actions_path = inventory['literal_source_actions']['path']
literal_actions = read(actions_path)['source_actions']
crosswalk_path = P + 'continuity-prep/generated/assignment-crosswalk-v1.json'
owners = {x['commitment_id']: x['primary_lane'] for x in read(crosswalk_path)['crosswalk']}
parents_original = {x['commitment_id']: x for x in inventory['parent_records']}
bindings_original = {(x['commitment_id'], x['facet_id']): (i, x) for i, x in enumerate(inventory['incidences'])}

sealed = [
    'analytic/seal-v1.json', 'analytic/manifest-v1.json', 'analytic/advisory-v1.json',
    'geometry/seal-v2.json', 'geometry/advisory-packet-v2.json',
    'integral-history/seal-v1.json', 'integral-history/advisory-packet-v1.json',
    'review-integral/seal-v1.json', 'review-integral/finaladvisory-v1.json',
    'review-analytic/seal-v2.json', 'review-analytic/seal-v1.json', 'review-analytic/advisory-v1.json',
    'review-analytic/review-qualifications-v2.json',
]
for name in sealed: check_all_files(read(P + name), P + name)
for name in ['continuity-prep/generated/bundle-v1.json', 'root/inventory-execution-adoption-v1.json']:
    check_all_files(read(P + name), P + name)

# Resolve all current context occurrences and full parents. Counts alone do not
# establish receiver pertinence, mathematical progress, or research closure.
for i, x in enumerate(contexts): check_address(x, docs, 'current-context/' + str(i))
for x in inventory['parent_records']: check_address(x['question_record'], docs, 'parent/' + x['commitment_id'])
for x in literal_actions: check_address(x['full_action_ref'], docs, 'literal-action/' + str(x['action_index']))

lane_specs = {
    'analytic': ('analytic/receiver-passes-v1.json.gz', 'receivers', 'analytic/facet-source-role-plans-v1.json', 'plans', 'analytic/parent-passes-v1.json', 'parents', 'analytic/source-passes-v1.json', 'source_passes'),
    'geometry': ('geometry/517-complete-literal-binding-passes-v1.json.gz', 'bindings', 'geometry/172-authored-facet-receiver-tests-v1.json', 'facets', 'geometry/16-primary-parent-passes-v1.json', 'parents', 'geometry/12-complete-literal-action-passes-v1.json', 'source_actions'),
    'integral-history': ('integral-history/all676-literal-binding-investigations-v1.json.gz', 'rows', 'integral-history/all233-authored-facet-investigations-v1.json', None, 'integral-history/all30-parent-investigations-v1.json', None, 'integral-history/all22-original-literal-action-source-role-crosswalk-v1.json.gz', 'rows'),
}
qualifications = {
    'analytic': ['analytic/literal-facet-qualifications-v3.json', 'review-analytic/review-qualifications-v2.json'],
    'geometry': ['geometry/operative-baseline-and-descent-qualification-v1.json', 'geometry/operative-qualifications-v1.md', 'geometry/CM19-residue-index-qualification-v1.json'],
    'integral-history': ['integral-history/literal-clock-schedule-qualification-v1.json', 'integral-history/presentation-qualification-v1.json'],
}
qualified_analytic = {x['facet_id']: i for i, x in enumerate(read(P + qualifications['analytic'][0])['qualifications'])}
all_rows, parent_rows, source_rows, lane_counts = [], [], [], {}
authored_tables = {}
for lane, spec in lane_specs.items():
    bp, bk, fp, fk, pp, pk, sp, sk = spec
    bp, fp, pp, sp = [P + x for x in [bp, fp, pp, sp]]
    br, fr, pr, sr = [read(x) for x in [bp, fp, pp, sp]]
    br, fr, pr, sr = br[bk], (fr[fk] if fk else fr), (pr[pk] if pk else pr), sr[sk]
    facets = {x['facet_id']: (i, x) for i, x in enumerate(fr)}
    table_path = P + {'analytic':'analytic/literal-facet-tests-v2.tsv','geometry':'geometry/authored-facet-tests-v1.tsv','integral-history':'integral-history/manual-facet-investigations-v2.tsv'}[lane]
    with local(table_path).open(newline='') as f: table = list(csv.reader(f, delimiter='\t'))
    if lane != 'geometry': table = table[1:]
    assert len(table) == len(fr)
    authored_tables[lane] = dict(table=pin(table_path), individually_authored_rows=len(table), full_authored_record=pin(fp), authority='Literal engineering comparison only; no mathematical coverage claim.')
    for i, t in enumerate(table):
        assert int(t[0]) == i
        probe = fr[i][{'analytic':'NEW_mathematical_probe','geometry':'authored_new_receiver_test','integral-history':'authored374_probe_and_feedback'}[lane]]
        if lane == 'analytic': assert t[3] == probe
        elif lane == 'geometry': assert t[2] == probe
        elif fr[i]['facet_index'] not in [111,123]: assert t[1] == probe
    byparent = {}
    for i, x in enumerate(pr):
        cid = x['commitment_id']; assert owners[cid] == lane
        r = dict(commitment_id=cid, lane=lane, root_adjudicated=False, evidence=ref(pp, ('/' + pk if pk else '') + '/' + str(i)), full_original_parent_ref=direct_context(parents_original[cid]['question_record'], docs), original_completion_test=parents_original[cid]['original_completion_test'], authority='ENGINEERING-ADDRESS-AND-FROZEN-AUTHORED-PASS-PROPOSAL', qualifications=[pin(P + q) for q in qualifications[lane]])
        byparent[cid] = r; parent_rows.append(r)
    byaction = collections.defaultdict(list)
    for i, x in enumerate(sr):
        ordinal = x[{'analytic':'global_source_inventory_index','geometry':'inventory_ordinal','integral-history':'global_original_ordinal'}[lane]]
        lit = literal_actions[ordinal]; assert lit['commitment_id'] == x['commitment_id']
        r = dict(global_source_inventory_index=ordinal, commitment_id=x['commitment_id'], lane=lane, root_adjudicated=False, evidence=ref(sp, '/' + sk + '/' + str(i)), original_literal_action_ref=direct_context(lit['full_action_ref'], docs), original_literal_action_index_ref=ref(actions_path, '/source_actions/' + str(ordinal)), actual_original_action_closed=False, source_theorem_imported=False, authority='ADVISORY-SOURCE-ROLE-ADDRESS; ROOT-PERTINENCE-PASS-REQUIRED')
        source_rows.append(r); byaction[x['commitment_id']].append(r)
    lane_context_count = 0
    for i, x in enumerate(br):
        cid, fid = ((x['binding']['commitment_id'], x['binding']['facet_id']) if lane == 'analytic' else (x.get('commitment_id',x.get('parent')), x.get('facet_id',x.get('facet'))))
        ii, original = bindings_original[cid, fid]
        assert not original['completed_local_input_only'] and owners[cid] == lane
        fi, f = facets[fid]
        context_refs = [contexts[j] for j in original['context_indices']]
        actual_refs = (read(P+'analytic/literal-binding-inputs-v1.json.gz')['bindings'][i]['all_context_refs'] if lane=='analytic' else x['all_literal_history_context_refs'] if lane=='geometry' else x['all_context_refs'])
        expected = {(y['document'], y['json_pointer'], y['canonical_sha256']) for y in context_refs}
        got = {(y['document'], y['json_pointer'], y['canonical_sha256']) for y in actual_refs}
        assert expected == got, (lane,i,'context-reference-loss')
        chain = (read(P+'analytic/literal-binding-inputs-v1.json.gz')['bindings'][i]['original_operative_reconstruction_chain'] if lane=='analytic' else x['original_operative_reconstruction_chain'] if lane=='geometry' else x['original_reconstruction_chain'])
        for j, entry in enumerate(chain):
            check_address(entry.get('full_row_ref', entry.get('full_registered_context_ref')), docs, f'{lane}/{i}/historical-chain/{j}', override=entry['document_pin'])
        # Explicitly inspect full current/original input pointers in their own
        # document namespaces, while retaining each advisory row intact.
        for field in ['full_literal_input_ref','full_literal_current_context_ref','full_literal_original_operative_ref','literal_binding_ref','authored_facet_test_ref','source_profile_ref']:
            if field in x: check_address(x[field], docs, f'{lane}/{i}/{field}')
        row = dict(commitment_id=cid, facet_id=fid, lane=lane, root_adjudicated=False, automatic_promotions=0, engineering_status='RESOLVED-FROZEN-ADDRESSES-PENDING-ROOT-MATHEMATICAL-ADJUDICATION', original_parent_closed=False,
            pass_ref=ref(bp,'/'+bk+'/'+str(i)), individually_authored_facet_ref=ref(fp,('/'+fk if fk else '')+'/'+str(fi)), inventory_binding_ref=ref(inventory_path,'/incidences/'+str(ii)),
            full_original_parent_ref=direct_context(parents_original[cid]['question_record'],docs), original_completion_test=parents_original[cid]['original_completion_test'],
            all_full_original_context_refs=[direct_context(y,docs) for y in context_refs], original_operative_reconstruction_chain=chain,
            parent_pass_ref=byparent[cid]['evidence'], source_action_pass_refs=[r['evidence'] for r in byaction[cid]], controlling_qualification_refs=[pin(P+q) for q in qualifications[lane]],
            retained_guard_and_operand_authority='The full original/current documents and paired historical document pins control; projections and routing are advisory. Root must check the receiver question and mathematical/source pertinence.',
            mathematical_source_evidence=dict(authored_receiver_probe=f[{'analytic':'NEW_mathematical_probe','geometry':'authored_new_receiver_test','integral-history':'authored374_probe_and_feedback'}[lane]], proof=pin(P+lane+'/proofs-v1.md'), source_and_probe_full_record=ref(bp,'/'+bk+'/'+str(i)), source_action_records=[r['evidence'] for r in byaction[cid]], source_theorem_imported=False, automatic_promotions=0))
        if lane=='analytic':
            row['mathematical_source_evidence'].update(proof_sections=x['proof_sections'], source_first_query_ref=x['source_first_query_ref'], manual_original_guards=f['literal_guards'], source_action_local_roles=f['source_action_roles'], exact_missing_original_producer=x['exact_missing_original_producer_operand'])
            if fid in qualified_analytic: row['controlling_changed_input_qualification']=ref(P+qualifications['analytic'][0],'/qualifications/'+str(qualified_analytic[fid]))
        elif lane=='geometry':
            row['mathematical_source_evidence'].update(question_proposal_probe_feedback=x['question_proposal_probe_feedback'], binding_specific_feedback=x['binding_specific_feedback'], source_profile_ref=f['source_profile_ref'], literal_current_guards=x['literal_current_guards'],literal_original_guards=x['literal_original_guards'])
        else:
            row['mathematical_source_evidence'].update(source_premise_boundary=x['source_premise_boundary'], root_metadata_facet_query=x['root_metadata_facet_query'], root_metadata_parent_query=x['root_metadata_parent_query'], literal_probe=x['authored_facet_probe'], parent_context_test=x['authored_parent_context_test'], original_guard_projection=x['original_guards'], current_guard_projection=x['current_guards'])
            if fi in [111,123]: row['corrected_literal_clock_table_row']=dict(manifest=pin(table_path),line_number=fi+2,literal_fields=table[fi])
        lane_context_count += len(context_refs); all_rows.append(row)
    lane_counts[lane]=dict(bindings=len(br),authored_facets=len(fr),parents=len(pr),global_literal_actions=len(sr),operative_context_occurrences=lane_context_count)

pairs={(r['commitment_id'],r['facet_id']) for r in all_rows}
expected_pairs={k for k,(_,v) in bindings_original.items() if not v['completed_local_input_only']}
assert len(all_rows)==len(pairs)==1838 and pairs==expected_pairs
assert len({r['facet_id'] for r in all_rows})==464
assert len(parent_rows)==len({r['commitment_id'] for r in parent_rows})==63
assert len(source_rows)==len({r['global_source_inventory_index'] for r in source_rows})==46
assert {r['global_source_inventory_index'] for r in source_rows}==set(range(46))
completed=[]
for (cid,fid),(i,x) in bindings_original.items():
    if x['completed_local_input_only']:
        completed.append(dict(commitment_id=cid,facet_id=fid,completed_local_input_only=True,root_adjudicated=False,inventory_binding_ref=ref(inventory_path,'/incidences/'+str(i)),all_full_original_context_refs=[direct_context(contexts[j],docs) for j in x['context_indices']],remaining_parent_pending=True))
assert len(completed)==10
full_contexts=sum(len(r['all_full_original_context_refs']) for r in all_rows+completed)
assert full_contexts==4771
large=sorted([dict(path=str(p.relative_to(R)),bytes=p.stat().st_size) for p in (R/P).rglob('*') if p.is_file()], key=lambda p:p['bytes'], reverse=True)
oversized=[x for x in large if x['bytes']>=100_000_000]
if oversized: issues.append(dict(kind='individual-campaign-artifact-100MB',files=oversized))

proposal=save('coverage-proposal-v1.json',dict(schema='Theory374EngineeringCoverageProposal-v1',authority='ENGINEERING-ONLY. Neither counts, hashes, exact addresses nor authored-row existence establish substantive mathematical coverage. Root sole receiver-local and source admission.',root_adjudicated=False,automatic_promotions=0,bindings=1838,operative_facets=464,parents=63,source_actions=46,all_historical_context_occurrences=4771,completed_local_input_bindings=10,lane_counts=lane_counts,rows=all_rows,parent_rows=parent_rows,source_action_rows=source_rows,completed_local_input_rows=completed,authored_tables=authored_tables,namespace_rule='A historical full_row_ref.document is resolved with its sibling document_pin. Never substitute the current inventory documents table.',source_theorem_imports_inferred=0,original_parents_closed=0,new_native_ports_inferred=0))
verification=save('engineering-verification-v1.json',dict(schema='Theory374EngineeringVerification-v1',root_adjudicated=False,automatic_promotions=0,input_seals=[pin(P+x) for x in sealed],file_pin_checks=list(file_checks.values()),canonical_address_checks=list(address_checks.values()),issues=issues,lane_counts=lane_counts,full_context_occurrences=full_contexts,completed_local_inputs=10,individual_campaign_file_limit_bytes=100_000_000,individual_campaign_files_checked=len(large),oversized=oversized,largest_files=large[:12],scope_digest=pin(P+'execution-scope-v1.json'),proposal=proposal,mathematical_substantive_coverage_claimed=False))
print(json.dumps(dict(status='ENGINEERING-ONLY',proposal=proposal,verification=verification,file_pins=len(file_checks),canonical_addresses=len(address_checks),issues=len(issues),lane_counts=lane_counts,full_contexts=full_contexts)))
