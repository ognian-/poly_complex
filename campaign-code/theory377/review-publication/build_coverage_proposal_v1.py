"""Lossless address and actual-evidence audit; no mathematical promotion.

The analytic author's prospective plans remain unchanged. Actual analytic
coverage comes only from the independent reviewer's guard-probe supplement.
Run before publication; all outputs stay in review-publication.
"""
import collections, hashlib, json, runpy
from audit_support_v1 import *

adapter = runpy.run_path(str(ROOT / (PREFIX+'continuity-prep/read_inventory_v1.py')))['Adapter']()
inventory = adapter.inventory
counts = adapter.counts()
docs = adapter.documents
ip = PREFIX+'continuity-prep/generated/operative-inventory-v1.json'
gp = PREFIX+'root/prospective-guard-context-index-v1.json'
guards = read(gp)
guard_rows = {(r['commitment_id'],r['facet_id']):(kind,i,r)
              for kind in ('bindings','completed_input_bindings')
              for i,r in enumerate(guards[kind])}
entries = {(r['commitment_id'],r['facet_id']):(i,r)
           for i,r in enumerate(inventory['incidences'])}
parents = {cid:adapter.parent_payload(cid,full_record=True) for cid in adapter.parents}
for r in adapter.contexts: address(r,docs)
for a in adapter.actions: assert address(a['full_action_ref'],docs)==a['literal_action']
walk_pins(read(PREFIX+'root/inventory-execution-adoption-v1.json'))
seals=[]
for lane in ('integral-history','geometry','analytic','review-integral','review-analytic','review-geometry'):
    for name in ('advisory-v1.json','seal-v1.json'):
        path=PREFIX+lane+'/'+name
        if local(path).exists():
            walk_pins(read(path));seals.append(pin(path))

specs={
 'integral-history':('integral-history','all753-binding-passes-v1.json.gz','rows','all260-facet-passes-v1.json.gz','rows','all30-parent-passes-v1.json.gz','rows','all22-source-action-probes-v1.json.gz','','all19-completed-input-uses-v1.json','rows'),
 'geometry':('geometry','633-individual-binding-passes-v1.json.gz','bindings','217-individual-facet-passes-v1.json','facets','16-individual-parent-passes-v1.json.gz','parents','12-literal-GLOBAL-source-action-passes-v1.json.gz','actions','9-completed-local-input-policies-v1.json.gz','inputs'),
 'analytic':('review-analytic','actual-binding-probes-v1.json.gz','','actual-facet-probes-v1.json','','actual-parent-probes-v1.json','','actual-source-action-probes-v1.json','','completed-input-audit-v1.json','')}
rows=[];parent_rows=[];action_rows=[];completed=[];nulls=[];lane_counts={};source_anchors=[]
def seq(path,key):
    value=read(path)
    return value[key] if key else value
def ptr(key,i):return ('/'+key if key else '')+'/'+str(i)
def queries(cid,fid=None):
    return {kind:{what:pin(PREFIX+'root/'+kind+'/queries/'+what+'/'+ident+'.json.gz')
                  for what,ident in [('parent',cid)]+([('facet',fid)] if fid else [])}
            for kind in ('metadata','written-proposals')}
def verify_source_pins(value):
    if isinstance(value,dict):
        if {'path','sha256'}<=value.keys() and ('poly-assist' in value['path'] or '/preprints/' in value['path']):
            check_pin(value);source_anchors.append(pin(value['path']))
        for child in value.values():verify_source_pins(child)
    elif isinstance(value,list):
        for child in value:verify_source_pins(child)

for lane,spec in specs.items():
    directory,bn,bk,fn,fk,pn,pk,sn,sk,cn,ck=spec
    bp,fp,pp,sp,cp=[PREFIX+directory+'/'+n for n in (bn,fn,pn,sn,cn)]
    br,fr,pr,sr,cr=[seq(p,k) for p,k in ((bp,bk),(fp,fk),(pp,pk),(sp,sk),(cp,ck))]
    assignment=adapter.assignment(lane)
    assert {r['commitment_id'] for r in pr}==set(assignment['primary_parent_ids'])
    assert {r['facet_id'] for r in fr}==set(assignment['owned_facet_ids'])
    fmap={r['facet_id']:(i,r) for i,r in enumerate(fr)}
    pmap={};amap=collections.defaultdict(list)
    for i,p in enumerate(pr):
        cid=p['commitment_id'];old=parents[cid]
        if lane=='integral-history':literal=address(p['full_original_parent_record'])
        elif lane=='geometry':literal=p['full_original_parent']
        else:literal=old
        assert literal==old,('parent-literal-loss',lane,cid)
        if lane=='analytic':
            assert p['question']==old['question'] and p['completion_test']==old['completion_test']
            assert p['actual_result'] and p['actual_composition_probe']
        out=dict(commitment_id=cid,lane=lane,root_adjudicated=False,
                 evidence=ref(pp,ptr(pk,i)),full_original_parent_ref=direct(adapter.parents[cid]['question_record'],docs),
                 original_completion_test=old['completion_test'],full_parent_closed=False,
                 actual_current_queries=queries(cid))
        pmap[cid]=out;parent_rows.append(out)
    for i,a in enumerate(sr):
        ordinal=a[{'integral-history':'inventory_ordinal','geometry':'GLOBAL_ordinal','analytic':'global_inventory_ordinal'}[lane]]
        old=adapter.actions[ordinal]
        assert ordinal in assignment['owned_source_action_indices']
        assert a['commitment_id']==old['commitment_id']
        if lane=='integral-history':
            assert a['literal_source_action']==old['literal_action']['full_root_retained_source_action']['action']
            assert a['actual_witness'] and a['receiver_local_argument']
        else:
            got=dict(a['full_original_action' if lane=='geometry' else 'full_literal_action'])
            assert got.pop('inventory_ordinal')==ordinal and got==old
        verify_source_pins(a)
        out=dict(global_source_inventory_index=ordinal,commitment_id=old['commitment_id'],lane=lane,
                 root_adjudicated=False,evidence=ref(sp,ptr(sk,i)),
                 original_literal_action_ref=direct(old['full_action_ref'],docs),
                 original_action_closed=False,source_theorem_imported=False)
        action_rows.append(out);amap[old['commitment_id']].append(out['evidence'])
    lane_contexts=0
    for i,b in enumerate(br):
        cid,fid=b['commitment_id'],b['facet_id'];index,old=entries[cid,fid]
        assert old['operative_assignment_required'] and index in assignment['owned_incidence_indices']
        expected=adapter.binding_payload(cid,fid,all_contexts=True)
        if lane=='integral-history':
            full=address(b['full_binding_context'])
            assert full==expected,('literal-binding-loss',lane,cid,fid)
            alias=address(b['all_guard_aliases_including_literal_nulls'])
            assert alias['aliases']==adapter.guard_alias_payload(cid,fid)
            assert address(b['new_substantive_facet_pass'])==fmap[fid][1]
            assert b['parent_local_test']['actual_probe_execution_claimed'] is True
            result=b['parent_local_test']['equation_or_hostile']
        elif lane=='geometry':
            assert b['full_literal_binding_and_contexts']==expected,('literal-binding-loss',lane,cid,fid)
            assert b['all_guard_aliases']['aliases']==adapter.guard_alias_payload(cid,fid)
            assert b['new_receiver_pass']==fmap[fid][1] and b['actual_probe_execution_claimed'] is True
            result=b['new_receiver_pass']['actual_evaluated_receiver_pass']
        else:
            for authored,original in [('literal_original_operative_row','original_operative_row'),('all_context_refs','all_context_refs'),('complete_context_occurrences','complete_context_occurrences')]:
                assert b[authored]==expected[original],('literal-binding-loss',lane,cid,fid,authored)
            assert b['full_parent_question']==parents[cid]['question'] and b['literal_completion_test']==parents[cid]['completion_test']
            assert b['actual_bounded_guard_probe_performed'] is True
            assert b['registered_producer_obligation']==dict(commitment_id=cid,facet_id=fid)
            assert b['exact_missing_literal_input']
            result=b['actual_parent_guard_result']
        kind,gi,g=guard_rows[cid,fid]
        assert g['all_historical_context_refs']==expected['all_context_refs']
        assert g['original_operative_row']==expected['original_operative_row']
        assert g['original_operative_reconstruction_chain']==expected['original_operative_reconstruction_chain']
        for alias in g['all_observed_guard_alias_refs']:
            value=address(alias,guards['documents'])
            assert (value is None)==alias['literal_null']
            if value is None:nulls.append(dict(commitment_id=cid,facet_id=fid,ref=direct(alias,guards['documents'])))
        for hop in expected['original_operative_reconstruction_chain']:
            address(hop.get('full_row_ref',hop.get('full_registered_context_ref')),override=hop['document_pin'])
        fi,f=fmap[fid]
        performed=f['actual_bounded_guard_probe_performed'] if lane=='analytic' else f['actual_probe_execution_claimed']
        assert performed is True and result
        out=dict(commitment_id=cid,facet_id=fid,lane=lane,root_adjudicated=False,automatic_promotions=0,
                 original_parent_closed=False,engineering_status='LITERAL-INPUTS-AND-ACTUAL-ADVISORY-PROBE-RESOLVED; ROOT-MATHEMATICS-PENDING',
                 pass_ref=ref(bp,ptr(bk,i)),individually_authored_facet_ref=ref(fp,ptr(fk,fi)),
                 inventory_binding_ref=ref(ip,'/incidences/'+str(index)),
                 full_original_parent_ref=direct(adapter.parents[cid]['question_record'],docs),
                 original_completion_test=parents[cid]['completion_test'],
                 all_full_original_context_refs=[direct(r,docs) for r in expected['all_context_refs']],
                 full_current_context_ref=direct(expected['all_context_refs'][-1],docs),
                 full_original_registered_context_ref=direct(expected['all_context_refs'][0],docs),
                 original_operative_reconstruction_chain=expected['original_operative_reconstruction_chain'],
                 complete_literal_guards_and_aliases_ref=ref(gp,'/'+kind+'/'+str(gi)),
                 literal_original_operative_guards=expected['original_operative_row']['guards'],
                 parent_pass_ref=pmap[cid]['evidence'],source_action_pass_refs=amap[cid],
                 actual_current_queries=queries(cid,fid),
                 mathematical_source_evidence=dict(actual_bounded_probe_performed=True,receiver_specific_feedback=result,
                      authority='Advisory construction or bounded guard/missing-input test; root adjudication remains required.',
                      families_are_not_independent_construction_counts=True))
        if lane=='analytic':
            out['historical_prospective_author_plan_ref']=ref(PREFIX+'analytic/facet-passes-v1.json','/'+str(fi))
            out['source_proposed_test_executed_as_written']=f['source_proposed_test_executed_as_written']
            out['actual_guard_probe_family']=f['actual_guard_probe']['probe_id']
        rows.append(out);lane_contexts+=len(expected['all_context_refs'])
    for i,c in enumerate(cr):
        full=address(c['full_completed_lifecycle_and_binding']) if lane=='integral-history' else c['full_original_completed_input' if lane=='geometry' else 'literal_completed_input']
        ix=full['inventory_incidence_index'];entry=inventory['incidences'][ix]
        assert ix in assignment['completed_local_input_indices'] and entry['completed_local_input_only']
        expected=adapter.completed_local_input_payload(lane,all_contexts=True)
        expected=next(v for v in expected if v['inventory_incidence_index']==ix)
        assert full==expected,('completed-input-loss',lane,ix)
        completed.append(dict(commitment_id=entry['commitment_id'],facet_id=entry['facet_id'],lane=lane,
            completed_local_input_only=True,root_adjudicated=False,actual_use_or_preservation_ref=ref(cp,ptr(ck,i)),
            inventory_binding_ref=ref(ip,'/incidences/'+str(ix)),
            all_full_original_context_refs=[direct(adapter.contexts[j],docs) for j in entry['context_indices']],
            broad_original_parent_pending=True))
    lane_counts[lane]=dict(bindings=len(br),authored_facets=len(fr),parents=len(pr),global_literal_actions=len(sr),
                          operative_context_occurrences=lane_contexts,completed_local_inputs=len(cr))
    print(json.dumps(dict(lane=lane,counts=lane_counts[lane],status='ENGINEERING-CHECKED')),flush=True)

expected_pairs={k for k,(_,v) in entries.items() if v['operative_assignment_required']}
assert len(rows)==len(expected_pairs)==counts['operative_bindings']
assert {(r['commitment_id'],r['facet_id']) for r in rows}==expected_pairs
assert len({r['facet_id'] for r in rows})==counts['operative_facets']
assert len(parent_rows)==len({r['commitment_id'] for r in parent_rows})==counts['parents']
assert len(action_rows)==counts['literal_source_actions'] and {r['global_source_inventory_index'] for r in action_rows}==set(range(len(adapter.actions)))
assert len(completed)==counts['completed_local_input_bindings']
assert sum(len(r['all_full_original_context_refs']) for r in rows+completed)==counts['context_occurrences']
metadata=read(PREFIX+'root/metadata/receipt.json');written=read(PREFIX+'root/written-proposals/receipt-v1.json')
assert metadata['completed']==metadata['parents']+metadata['facets']==counts['parents']+counts['operative_facets']
assert metadata['logical_incidences']==counts['operative_bindings'] and metadata['Source_instances']==0
assert metadata['initial_complete_index_digest']==metadata['final_complete_index_digest']
assert written['request_count']==len(written['requests'])==metadata['completed']
assert written['status']=='PASS' and written['full_original_lexical_terms_preserved']
walk_pins(metadata);walk_pins(written)
reviewer_state={lane:dict(advisory_present=local(PREFIX+lane+'/advisory-v1.json').exists(),seal_present=local(PREFIX+lane+'/seal-v1.json').exists()) for lane in ('review-integral','review-analytic','review-geometry')}
summary=read(PREFIX+'review-analytic/actual-coverage-summary-v1.json')
assert summary['grouped_mathematical_probe_families']==44 and summary['seal_author_prospective_execution_claims']==0
loaded=adapter.verify()
proposal=save('coverage-proposal-v1.json',dict(schema='Theory377EngineeringCoverageProposal-v1',
    authority='ENGINEERING ONLY. Exact address conservation and actual advisory passages do not promote mathematics, certify source applicability, or close original questions. Root alone adjudicates.',
    root_adjudicated=False,automatic_promotions=0,bindings=counts['operative_bindings'],operative_facets=counts['operative_facets'],
    parents=counts['parents'],source_actions=counts['literal_source_actions'],all_historical_context_occurrences=counts['context_occurrences'],
    completed_local_input_bindings=counts['completed_local_input_bindings'],lane_counts=lane_counts,rows=rows,parent_rows=parent_rows,
    source_action_rows=action_rows,completed_local_input_rows=completed,input_seals=seals,reviewer_state=reviewer_state,
    prospective_metadata=pin(PREFIX+'root/metadata/receipt.json'),actual_written_proposals=pin(PREFIX+'root/written-proposals/receipt-v1.json'),
    complete_literal_guard_index=pin(gp),corrected_analytic_actual_coverage=pin(PREFIX+'review-analytic/actual-coverage-summary-v1.json'),
    shared_family_qualification='Integral260 facets share26 families; analytic258 facets share44 actual mathematical guard-probe families and include exact missing-input dispatches. Geometry217 literal facet probes share families. None is an independent proof count.',
    analytic_historical_plans='The original author258 prospective tests remain history; actual coverage is the independently reconstructed supplement, not an execution claim for those plans.',
    namespace_rule='Each reconstruction hop uses its own sibling document_pin; literal hash text and null aliases remain unchanged.',
    source_theorem_imports_inferred=0,original_parents_closed=0,new_native_ports_inferred=0),compact=True)
qualification=save('literal-guard-projection-audit-v1.json',dict(schema='Theory377LiteralGuardProjectionAudit-v1',root_adjudicated=False,
    automatic_promotions=0,null_guard_alias_occurrences=nulls,erased_guard_values=0,full_contexts_control=True,
    literal_original_and_current_contexts_compared=True,mathematical_authority_inferred=False),compact=True)
source_receipt=save('source-input-pin-verification-v1.json',dict(schema='Theory377SourceInputPinVerification-v1',status='PASS',
    primary_inputs=list({p['path']:p for p in source_anchors}.values()),all_sealed_file_pin_checks=list(FILE_CHECKS.values()),
    source_bytes_are_not_theorem_certificates=True,root_adjudicated=False,automatic_promotions=0),compact=True)
verification=save('engineering-verification-v1.json',dict(schema='Theory377EngineeringVerification-v1',status='PASS-ENGINEERING-ONLY',
    proposal=proposal,projection_qualification=qualification,source_pin_verification=source_receipt,lane_counts=lane_counts,
    reviewer_state=reviewer_state,canonical_address_checks=list(ADDRESS_CHECKS.values()),verified_inventory_documents=loaded,
    execution_scope=pin(PREFIX+'execution-scope-v1.json'),root_adjudicated=False,automatic_promotions=0,
    mathematical_substantive_coverage_claimed=False),compact=True)
print(json.dumps(dict(status='PASS-ENGINEERING-ONLY',proposal=proposal,verification=verification,reviewer_state=reviewer_state)))
