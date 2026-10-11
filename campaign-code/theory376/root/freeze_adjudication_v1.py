"""Root-only explicit mathematical decisions after fresh independent reviews."""
from pathlib import Path
import copy, hashlib, json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory376/'
pins={}
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    if p not in pins:
        b=(R/p).read_bytes(); pins[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return pins[p]
def canon(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def freeze(p,x):
    b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    assert len(b)<100_000_000
    f=R/p
    if f.exists(): assert f.read_bytes()==b,p
    else: f.write_bytes(b)
    return pin(p)
def ref(p,ptr,x):
    b=canon(x)
    return dict(manifest=pin(p),json_pointer=ptr,canonical_bytes=len(b),canonical_sha256=hashlib.sha256(b).hexdigest())
reviews=[D+'review-'+lane+'/final-advisory-v1.json' for lane in ['geometry','integral','analytic']]
seals=[D+'review-'+lane+'/seal-v1.json' for lane in ['geometry','integral','analytic']]
verified=[]
for p in reviews:
    x=read(p); assert 'blocking_issues' in x and x['blocking_issues']==[],p
for p in seals:
    x=read(p)
    ps=x.get('files',x.get('artifacts',x.get('all_artifact_pins',[])))
    assert ps,p
    if isinstance(ps,dict):ps=list(ps.values())
    for q in ps+[x['advisory']]:
        a=pin(q['path']);assert a['bytes']==q['bytes'] and a['sha256']==q['sha256'],q['path'];verified.append(a)
pp=D+'review-publication/coverage-proposal-v1.json'
p=read(pp)
assert p['root_adjudicated'] is False and len(p['rows'])==2259 and len(p['parent_rows'])==63 and len(p['source_action_rows'])==46
assert len({(x['commitment_id'],x['facet_id']) for x in p['rows']})==2259
note=(R/(D+'root/mathematical-adjudication-draft-v1.md')).read_text()
note=note.replace('mathematical adjudication draft','mathematical adjudication')
note=note.replace('This draft is not admission. The explicit whitelist will be frozen only after\nall fresh reviews and the complete receiver-coverage proposal are checked.',
    'Root admits exactly the explicit whitelist frozen beside this adjudication.\nAll three fresh mathematical reviews and the complete receiver-coverage proposal\nhave been checked. Their qualifications remain operative.')
note=note.replace('Root will publish only explicitly reviewed scoped records','Root publishes only explicitly reviewed scoped records')
note+='\n\nThe retained-chart metric variance is explicit: for forward J, J-transpose J\nis the pullback of Euclidean output metric. Expressing Euclidean input metric\nin output coordinates instead gives J-inverse-transpose J-inverse. Both have\ndeterminant1; the graph metric has determinant n+2. All fresh review qualifications\nand the engineering canonical-encoding qualification are retained by reference.\nThere are24 scoped records and24 separately conserved remaining questions, not\n48 independent mathematical families. Nine binding-local tests in four named\nfacets become inputs; none of63 broad parents or15 benchmark gates closes.\n'
nf=R/(D+'root/mathematical-adjudication-v1.md')
assert not nf.exists();nf.write_text(note)
corrections=[D+'analytic/proof-qualifications-v1.md',D+'analytic/proof-qualifications-v2.md',D+'root/changed-producer-feedback-v1.md',D+'review-publication/null-and-projection-qualification-v1.json']
freeze(D+'root/reviewed-mathematics-freeze-v1.json',dict(schema='RootReviewedMathematicsFreeze-v1',root_adjudicated=True,
    root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),reviews=[pin(z) for z in reviews],review_seals=[pin(z) for z in seals],
    lane_advisories=[pin(D+l+'/advisory-v1.json') for l in ['geometry','integral-history','analytic']],corrective_evidence=[pin(z) for z in corrections],
    engineering_coverage=pin(pp),verified_review_pins=len(verified),unresolved_blocking_issues=[],automatic_promotions=0,new_native_ports=0,all15_hard_gates_open=True))
sources=[dict(path=D+'root/'+name,record_kind='from-record',lane=lane) for name,lane in [
    ('normalized-geometry-candidates-v1.json','geometry'),('normalized-integral-candidates-v1.json','integral-history'),
    ('scoped-written-candidates-v1.json','integral-history'),('normalized-analytic-candidates-v1.json','analytic'),('retained-chart-candidate-v1.json','analytic')]]
raw=[(s,x) for s in sources for x in read(s['path'])['records']]
assert len(raw)==36 and len({x['id'] for s,x in raw})==36
authority={x['id']:'independently-reconstructed-scoped-written-result-with-explicit-classical-or-source-imports' for s,x in raw if x['record_kind']=='scoped-result'}
assert len(authority)==24
for k in ['t376-CM19-Fermat19-threebranch-type-exclusion','t376-CM15-integral-Lie-bracket-saturation','t376-CM19-isogeny-spin-metric-separation']:
    authority[k]='independently-reconstructed-exact-computational-certificate-with-scoped-derivation'
qual={}
geo=read(reviews[0])
for a in geo['candidate_adjudications']:
    qual[a['id']]=dict(additional_guards=[a['required_qualification']])
qual['t376-CM19-divisor-calculus-and-surface-parity-obstruction']['statement']='The divisor/homomorphism/Pontryagin/Fourier calculus on arbitrary C/B powers preserves even aggregate C and B degrees and cannot supply the mixed odd-odd seed. Complete-intersection surfaces and their finite covers have zero ordered period for maps inherited from ambient C/B powers; product-of-curves-dominated surfaces have the stated zero mixed period. New H1 maps on covers are not excluded.'
qual['t376-CM15-integral-Lie-bracket-saturation']['remaining_operand']='The commutator application and finite bad-prime local stabilizers are supplied by the companion result. Verify actual good-prime compact models and identical lift normalization for a global level; retain the independent marked surface/period/cycle obligations.'
qual['t376-native-degree-two-alternating-rank-choice-entropy']=dict(additional_guards=['Independent hostile: class3e1 wedge e2 and H=<e1,e2> mod3 pass radical containment but pair to1/3 on (e1/3,e2/3), so integral descent fails. Full integral divisibility remains a successor test.'])
qual['t376-retained-Gamma-Poisson-chart-metric-fibres']=dict(additional_guards=['For forward chart derivative J, J^T J is the pullback Euclidean output metric. Transporting Euclidean input metric into output coordinates gives J^(-T)J^(-1); both have determinant1. The appended graph metric is I+11^T.'])
qual['t376-analytic-contact-full-local-tensor-constructor']=dict(additional_guards=['All arrays through derivative order4 are constructed. Cost is bounded in the finite output size; no uniform polynomial claim in an unbounded derivative order.'])
qual['t376-analytic-actual-theta-weight10-full-filtered-transition']=dict(additional_guards=['Complete transition for the three named quadratic generators with all lower terms; no all-weight invariant-generation theorem or global classification of the full weight10 module.'])
qual['t376-analytic-whole-joint-sharp-scalar-reset']=dict(additional_guards=['The stated complete entropy consequence uses finite-tracial ancillas with the SAME retained input marginal; scalar CP sharpness is separate from optimal entropy or completeLSI.'])
freeze(D+'root/explicit-root-whitelist-v1.json',dict(schema='ExplicitRootMathematicalWhitelist-v1',accepted_record_ids=[x['id'] for s,x in raw],candidate_sources=sources,authority_by_id=authority,operative_record_qualifications=qual,automatic_promotions=0,source_records_unchanged=True,broader_parents_closed=0))
common=dict(root_adjudicated=True,original_parent_closed=False,broader_original_completion_test_satisfied=False,automatic_promotions=0,mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),qualification_refs=[pin(z) for z in corrections]+[pin(z) for z in reviews])
rows=[dict(common,commitment_id=x['commitment_id'],facet_id=x['facet_id'],full_engineering_binding_ref=ref(pp,'/rows/'+str(i),x),disposition='Substantive bounded receiver construction, source investigation or literal prospective guard test; shared mechanism families are not independent solutions; complete context and original completion remain controlling.') for i,x in enumerate(p['rows'])]
prs=[dict(common,commitment_id=x['commitment_id'],full_engineering_parent_ref=ref(pp,'/parent_rows/'+str(i),x),status='partial') for i,x in enumerate(p['parent_rows'])]
ars=[dict(common,global_source_inventory_index=x['global_source_inventory_index'],commitment_id=x['commitment_id'],full_engineering_source_action_ref=ref(pp,'/source_action_rows/'+str(i),x),original_action_closed=False,source_theorem_imported=False) for i,x in enumerate(p['source_action_rows'])]
freeze(D+'root/complete-receiver-coverage-v1.json',dict(schema='RootCompleteReceiverCoverage-v1',root_adjudicated=True,parents=63,operative_facets=554,bindings=2259,all_historical_context_occurrences=5218,source_actions=46,authored_facet_roles=702,engineering_proposal=pin(pp),rows=rows,parent_rows=prs,source_action_rows=ars,completed_local_input_bindings=36,full_context_reference_rule='Resolve full pinned original/current/history namespaces; null projections do not erase guards. The engineering proposal records exact JSON canonicalization variants without altering literal payloads.',automatic_promotions=0))
completed=copy.deepcopy(read('campaign-code/theory375/root/local-debt-lifecycle-v1.json'))
assert len(completed['completed_bindings'])==36
mapping={
 't375-analytic-actual-whole-reset-optimum':['t376-analytic-whole-joint-sharp-scalar-reset'],
 't370-analytic-inverse-weighted-Stein-feature-hostile':['t376-analytic-fractional-characteristic-Stein-RKHS'],
 '370-frontier-analytic-inverse-weighted-Stein-feature-hostile':['t376-analytic-fractional-characteristic-Stein-RKHS'],
 't375-unpunctured-positive-scalar-pi1-map-obstruction-remaining-operand':['t376-native-arbitrary-prescribed-pi1-existence']}
relations=[];counts={k:0 for k in mapping}
for i,row in enumerate(p['rows']):
    f=row['facet_id']
    if f not in mapping:continue
    counts[f]+=1
    binding=dict(commitment_id=row['commitment_id'],facet_id=f,status='completed-local-test',broader_parent_closed=False,full_original_binding_ref=ref(pp,'/rows/'+str(i),row),literal_old_completion_and_guard_context_ref=row['full_current_context_ref'],new_scoped_producers=mapping[f],evidence=[pin(z) for z in reviews]+[pin(z) for z in corrections]+[pin(D+'root/mathematical-adjudication-v1.md')],remaining_comparison='Only the literal local test is answered: integrated whole scalar-reset improvement, full shifted finite-Exp/infinite-mean Stein reapplication, or continuous unpunctured-source prescribed-pi1 existence. Original native execution, entropy-optimal constant, full higher maps and broader parent tests remain pending.')
    completed['completed_bindings'].append(binding)
    relations.append(dict(source=mapping[f][0],target=f,commitment_id=row['commitment_id'],evidence=binding['evidence']))
assert sorted(counts.values())==[2,2,2,3] and sum(counts.values())==9
completed.update(current_campaign='Theory376',new_exact_local_discharges=9,current_precise_facet_discharges=counts,root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'))
assert len(completed['completed_bindings'])==45
freeze(D+'root/local-debt-lifecycle-v1.json',completed)
freeze(D+'root/local-discharge-relations-v1.json',dict(rows=relations,all_broad_original_parents_pending=True,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-ADJUDICATED',scoped=24,explicit_pending=12,coverage=2259,new_local_bindings=9,historical_completed=45)))
