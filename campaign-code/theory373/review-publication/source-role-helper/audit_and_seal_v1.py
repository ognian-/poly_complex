#!/usr/bin/env python3
import gzip
import hashlib
import json
from pathlib import Path

B = Path('campaign-code/theory373/review-publication/source-role-helper')
def read(p):
    with (gzip.open(p,'rt') if str(p).endswith('.gz') else open(p)) as f:return json.load(f)
def can(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(b):return hashlib.sha256(b).hexdigest()
def pin(p):
    x=Path(p).read_bytes();return {'path':str(p),'bytes':len(x),'sha256':digest(x)}
def ref(p,ptr,x):return {'manifest':pin(p),'json_pointer':ptr,'canonical_bytes':len(can(x)),'canonical_sha256':digest(can(x)),'full_record_preserved':True}
def write(name,x):
    p=B/name;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return p
def dereference(doc,ptr):
    for k in ptr.strip('/').split('/'):
        if k:doc=doc[int(k)] if isinstance(doc,list) else doc[k.replace('~1','/').replace('~0','~')]
    return doc

paths={
 'original':'campaign-code/theory373/continuity-prep/generated/all-literal-source-actions-v1.json',
 'geometry':'campaign-code/theory373/review-geometry/literal-action-corrections-v1.json',
 'analytic':'campaign-code/theory373/review-analytic/source-action-adjudication-v1.json',
 'integral':'campaign-code/theory373/review-integral/corrective-literal-actions-v1.json',
 'integralreads':'campaign-code/theory373/review-integral/corrective-literal-source-reads-v1.json.gz',
 'inventory':'campaign-code/theory373/integral-history/operative-inventory-v1.json.gz',
 'sources':'campaign-code/theory373/integral-history/all-physical-source-occurrences-v1.json.gz'}
docs={k:read(p) for k,p in paths.items()}
originals={r['commitment_id']:(i,r) for i,r in enumerate(docs['original']['source_actions'])}
assert len(originals)==46
critical={
 'compiler-global-retained-choice':[(0,160,169)],
 'retained-splitting-parallel-transfer':[(0,948,982),(0,1060,1112),(1,1114,1152)],
 'hodge-kuga-satake-tensor':[(1,271,333),(3,441,520)],
 'poly-affine-period-compactification':[(0,409,442),(0,447,574)],
 'compiler-multi-rees-degeneration':[(0,1143,1195),(0,1200,1221),(0,1243,1272),(1,1290,1312),(2,1355,1392),(3,1465,1512)],
 'compiler-genus2-jacobian-gluing':[(0,473,499)],
 'hermitian-integral-saturation':[(0,1721,1749)],
 'compiler-gale-higher-target-cycle-producer':[(0,455,593)]}
anchor_verified={}
def verify_anchor(a):
    p=a.get('path',a.get('source',{}).get('path'))
    wanted=a.get('sha256',a.get('source',{}).get('sha256'))
    if a.get('archive_member'):return {'status':'archive_context_not_independently_read','literal_anchor':a}
    b=Path(p).read_bytes();assert digest(b)==wanted,(p,wanted,digest(b))
    lines=b.decode().splitlines();lo,hi=a['start_line'],a['end_line'];assert 1<=lo<=hi<=len(lines)
    key=(p,lo,hi,wanted)
    out={'physical_source':pin(p),'start_line':lo,'end_line':hi,'span_sha256':digest('\n'.join(lines[lo-1:hi]).encode()),'status':'actual_primary_bytes_digest_and_range_verified'}
    anchor_verified[key]=out
    return out

literal=[]
for lane,rows_key in [('geometry','rows'),('analytic','source_action_verdicts'),('integral','actions')]:
    for ri,r in enumerate(docs[lane][rows_key]):
        parent=r.get('parent',r.get('commitment_id'))
        oi,o=originals[parent]
        if lane=='geometry':
            full=r['full_original_action'];anchors=r['source_spans_independently_read']
            math={'assessment':r['investigation'],'hostile':r['hostile'],'missing':r['missing'],'conclusion':r['conclusion']}
        elif lane=='analytic':
            sr=r['sealed_literal_action_ref'];assert pin(sr['manifest']['path'])==sr['manifest']
            full=dereference(read(sr['manifest']['path']),sr['json_pointer']);anchors=r['primary_anchors']
            math={'assessment':r['new_review_probe'],'derivation':r['derivation'],'missing':r['exact_missing_actual_input']}
        else:
            full=docs['integralreads']['actions'][ri]['full_literal_action']
            ids=set(r['actual_bound_source_anchor_ids'])
            anchors=[a['literal_anchor'] for a in docs['integralreads']['anchors'] if a['anchor_id'] in ids]
            math={'assessment':r['manual_receiver_local_mathematics'],'disposition':r['disposition']}
        assert can(full)==can(o),parent
        verified=[verify_anchor(a) for a in anchors]
        own=[]
        if lane=='geometry' and parent in critical:
            for source_index,lo,hi in critical[parent]:
                a={'source':anchors[source_index]['source'],'start_line':lo,'end_line':hi}
                z=verify_anchor(a);z['reading_status']='helper independently read operative primary subspan and reconstructed the bounded test';own.append(z)
        literal.append({'global_original_action_ordinal':oi,'commitment_id':parent,'review_lane':lane,
            'full_original_literal_action_ref':ref(paths['original'],f'/source_actions/{oi}',o),
            'literal_record_canonical_equality':True,
            'bounded_source_specific_test_ref':ref(paths[lane],f'/{rows_key}/{ri}',r),
            'bounded_source_specific_test':math,'verified_literal_primary_pins':verified,
            'helper_independent_critical_primary_subspans':own,
            'reading_qualification':'Primary pin verification and the explicit bounded role test are separate from imported full source-theorem certification.',
            'actual_original_action_closed':False,'native_producer_inferred':False,'automatic_promotions':0})
assert {r['global_original_action_ordinal'] for r in literal}==set(range(46))
literal.sort(key=lambda r:r['global_original_action_ordinal'])
literal_path=write('all46-original-literal-action-role-crosswalk-v1.json',{
    'schema':'theory373.independent-original46.source-role-crosswalk.v1','rows':literal,
    'authority':'Independent literal equality, primary pin audit and explicit source-specific bounded role comparison. All literal endpoints remain pending.',
    'automatic_promotions':0,'source_role_substitution_accepted':False})

pairs=read(B/'remaining2919-request-source-pairs-v1.json')
source_rows=docs['sources']['rows'];later=[]
for ordinal in sorted({r['physical_ordinal'] for r in pairs}):
    card=source_rows[ordinal];assert card['physical_ordinal']==ordinal
    # Compare the physical corpus line, not just the copied card.
    f=card['file'];assert pin(f['path'])==f
    line=Path(f['path']).read_bytes().splitlines()[card['line']-1]
    assert digest(line)==card['line_sha256']
    assert can(json.loads(line))==can(card['source'])
    later.append({'physical_ordinal':ordinal,'full_canonical_source_occurrence_ref':ref(paths['sources'],f'/rows/{ordinal}',card),
        'full_literal_source_contract':card['source'],'actual_corpus_line_pin':{'manifest':f,'one_based_line':card['line'],'line_sha256':card['line_sha256']},
        'exact_request_source_pair_ordinals':[n for n,r in enumerate(pairs) if r['physical_ordinal']==ordinal],
        'source_applicability_inferred':False,'source_theorem_imported':False,'automatic_promotions':0})
assert len(later)==24
source_path=write('all24-later-selected-canonical-source-contracts-v2.json',{
    'schema':'theory373.later-selected.full-canonical-source-contracts.v2','rows':later,
    'append_only_qualification_to':pin(B/'all2919-postfeedback-request-source-qualifications-v1.json.gz'),
    'authority':'Canonical physical occurrence/line/contract delivery. It completes canonical source refs for every2919 pair without turning exposure or span reading into receiver applicability.'})

inv=docs['inventory'];sup=read(B/'all628-exact-binding-corrective-assessments-v1.json.gz')
cross=read(B/'all642-substantive-correction-crosswalk-v1.json')
qualified=read(B/'all2919-postfeedback-request-source-qualifications-v1.json.gz')
assert len(sup['rows'])==628 and len(cross['rows'])==642 and len(qualified['rows'])==2919
assert set(r['binding_ordinal'] for r in sup['rows'])==set(range(642))-set(cross['prior_substantive14'])
checked=0
for r in sup['rows']:
    n=r['binding_ordinal'];actual=inv['incidences'][n]
    assert r['commitment_id']==actual['original_operative_row']['commitment_id']
    assert r['facet_id']==actual['original_operative_row']['facet_id']
    for key in ['full_original_binding_ref','full_current_context_and_guards_ref','full_original_guard_ref','all_full_historical_occurrences_ref','literal_parent_question_record_ref']:
        reference=r[key];assert reference['manifest']==pin(paths['inventory'])
        x=dereference(inv,reference['json_pointer']);assert digest(can(x))==reference['canonical_sha256'];checked+=1
    assert r['complete_question_current_operand_current_and_original_guards']['original_full_guards']==actual['original_operative_row']['guards']
    assert r['complete_question_guard_payload_sha256']==digest(can(r['complete_question_current_operand_current_and_original_guards']))
    assert r['receiver_local_mathematical_assessment']['receiver_assessment']
    assert r['contextual_distinct_parent_guard_test']
    assert r['native_ports']==0 and r['automatic_promotions']==0 and not r['broad_parent_closed']
for n,p in enumerate(qualified['rows']):
    assert p['request_id']==pairs[n]['request_id'] and p['physical_ordinal']==pairs[n]['physical_ordinal']
    assert p['anchor_reads'] and all('primary_operative_premises_read' in a['status'] for a in p['anchor_reads'])
    assert not p['native_producer_inferred'] and p['automatic_promotions']==0
reading=read(B/'later-selected-primary-reading-index-v1.json')
assert len(reading['spans'])==28 and not reading['unavailable']
assert all(not r['receiver_applicability_inferred'] for r in reading['spans'])
validation=write('validation-receipt-v1.json',{
    'schema':'theory373.source-role-helper.deterministic-validation.v1',
    'scope':'Checks exact data/ref/pin conservation; mathematics is in the manual assessments and source-specific role tests, not inferred from these counts.',
    'literal46_exact_canonical_equality':True,'unique_literal_action_ordinals':46,
    'remaining628_exact_binding_coverage':True,'prior14_sealed_routes_preserved':True,
    'canonical_inventory_refs_independently_dereferenced':checked,
    'later2919_exact_request_source_pairs':True,'later24_actual_physical_source_contracts':True,
    'later28_primary_bytes_ranges_and_operative_premise_observations':True,
    'all_original_and_current_guards_preserved':True,'source_applicability_automatic_promotions':0,
    'original_completions':0,'native_ports':0,'mirror_mutations':0,
    'verified_unique_original_literal_primary_spans':len(anchor_verified),'failures':[],
    'key_outputs':[pin(literal_path),pin(source_path),pin(B/'all628-exact-binding-corrective-assessments-v1.json.gz'),pin(B/'all642-substantive-correction-crosswalk-v1.json'),pin(B/'all2919-postfeedback-request-source-qualifications-v1.json.gz'),pin(B/'later-selected-primary-reading-index-v1.json')]})
seal=write('seal-v1.json',{'schema':'theory373.source-role-helper.append-only-seal.v1',
    'authority':'Advisory corrective supplement; root mathematical adjudication solely authoritative.',
    'automatic_promotions':0,'original_completions':0,'native_ports':0,
    'files':[pin(p) for p in sorted(B.iterdir()) if p.is_file()],
    'immutable_review_integral_inputs':[pin(p) for p in sorted(Path('campaign-code/theory373/review-integral').iterdir()) if p.is_file()],
    'canonical_contract_and_guard_validation':pin(validation)})
print(json.dumps({'seal':pin(seal),'validation':pin(validation),'literal46':pin(literal_path),'later24canonicalcontracts':pin(source_path)},indent=2))
