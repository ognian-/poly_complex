"""Root decision, explicit whitelist and compact lossless receiver coverage."""
from pathlib import Path
import copy, hashlib, json
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory375/'; pins={}
def read(p):return json.loads((R/p).read_bytes())
def canon(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(p):
    p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    if p not in pins:
        b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return pins[p]
def freeze(p,v):
    b=(json.dumps(v,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
    assert len(b)<100_000_000
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)
def ref(p,ptr,v):
    b=canon(v);return dict(manifest=pin(p),json_pointer=ptr,canonical_bytes=len(b),canonical_sha256=hashlib.sha256(b).hexdigest())
reviews=[D+'review-integral-final/final-advisory-v1.json',D+'review-analytic/finaladvisory-v1.json',D+'review-geometry/finaladvisory-v1.json']
seals=[D+'review-integral-final/seal-v1.json',D+'review-analytic/seal-v1.json',D+'review-geometry/seal-v1.json']
verified=[]
for p in seals:
    s=read(p)
    assert not s.get('blocking',s.get('blocking_issues',[])),p
    for q in s.get('all_artifact_pins',s.get('artifacts',s.get('artifact_pins',[])))+[s['advisory']]:
        a=pin(q['path']);assert a['bytes']==q['bytes'] and a['sha256']==q['sha256'];verified.append(a)
for p in reviews:assert not read(p).get('blocking',read(p).get('blocking_issues',[]))
note=(R/(D+'root/mathematical-adjudication-draft-v1.md')).read_text()
note=note.replace('mathematical adjudication draft','mathematical adjudication')
note=note.replace('This draft is not admission.','Root admits exactly the explicit whitelist frozen beside this adjudication.')
note=note.replace('Fresh\nskeptical reviews and a separate complete-context publication audit are required\nbefore this draft can be frozen as authority.','All three fresh skeptical reviews passed. Root accepts the scoped mathematics after reading their independent derivations and qualifications. The separate publication audit verifies references and complete-context conservation; it does not supply mathematical authority.')
note=note.replace('Root alone freezes the explicit statement whitelist after fresh\nreviews.','Root now freezes the explicit statement whitelist after fresh\nreviews.')
note+='\n\nFresh review packets are `review-integral-final/final-advisory-v1.json`, `review-analytic/finaladvisory-v1.json` and `review-geometry/finaladvisory-v1.json`, each with its sealed evidence. Root independently reconstructed the CM19 support counts, eight-vertex free cone Gram, exact bump energy and complete inverse-sinh coefficients. The initial root tree-distance implementation error and metadata Python-version qualification remain explicit; corrected exact receipts pass. Root admits32 scoped records and25 explicit questions. Each scoped remaining operand is separately conserved, reusing14 already separate analytic companions. No agreement, count, pin or stored primary span is treated as proof of an unconstructed receiver.\n'
nf=R/(D+'root/mathematical-adjudication-v1.md')
if nf.exists():assert nf.read_text()==note
else:nf.write_text(note)
corrections=[D+'analytic/afterfeedback-v1-timing-qualification.json',D+'analytic/cross-line-native-power-feedback-v1.json',D+'review-publication/null-convenience-projection-qualification-v1.json',D+'root/metadata-runtime-qualification-v1.json',D+'root/independent-core-first-attempt-qualification-v1.json',D+'review-integral-final/reviewer-execution-qualifications-v1.json']
freeze(D+'root/reviewed-mathematics-freeze-v1.json',dict(schema='RootReviewedMathematicsFreeze-v1',root_adjudicated=True,root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),reviews=[pin(p) for p in reviews],review_seals=[pin(p) for p in seals],lane_advisories=[pin(D+l+'/advisory-v1.json') for l in ['analytic','geometry','integral-history']],corrective_evidence=[pin(p) for p in corrections],independent_root_reconstruction=pin(D+'root/independent-core-reconstruction-v1.json'),verified_review_pins=len(verified),unresolved_blocking_issues=[],automatic_promotions=0,new_native_ports=0,all15_hard_gates_open=True))
sources=[dict(path=D+'analytic/scoped-records-v1.json',record_kind='scoped-result',lane='analytic'),dict(path=D+'analytic/pending-records-v1.json',record_kind='pending-question',lane='analytic'),dict(path=D+'geometry/typed-records-v1.json',record_kind='from-record',lane='geometry'),dict(path=D+'integral-history/scoped-mathematical-candidate-records-v1.json',record_kind='scoped-result',lane='integral-history'),dict(path=D+'root/scoped-written-candidates-v1.json',record_kind='scoped-result',lane='integral-history')]
raw=[(s,x) for s in sources for x in read(s['path'])['records']]
assert len(raw)==57 and len({x['id'] for s,x in raw})==57
authority={x['id']:'independently-reconstructed-written-receiver-local-proof' for s,x in raw if s['record_kind']=='scoped-result' or (s['record_kind']=='from-record' and x['record_kind']=='scoped-result')}
for i in authority:
    if any(k in i for k in ['weight3-determinant','smaller-elliptic','actual-C5-period','Weil-phase','common-Dirac','q2-symbol','jump-entropy','earlier-whole']):authority[i]='independently-reconstructed-scoped-written-result-with-explicit-classical-or-source-imports'
qual={}
changes={'t375-analytic-free-sharp-normal-density':('Optimal WHOLE joint reset/entropy, actual complete LSI and native finite-corner reference remain pending; the later all-positive BASE word CP floor is now supplied. Changed exponentially damped clock is a separate reopening.',[D+'analytic/free-end-oriented-CP-floor-proof-v1.md']), 't375-analytic-flat-power-normal-geometry':('The signed positive native X3 map and physical fine puncture-preimage radial comparison are now supplied. Full metric/prism/EML/Fermat/SNC/forcing, original81 state/core, native object and complete retained-history maps remain pending; retain opposite higher/cochain variance and the scalar choice fibre.',[D+'integral-history/primary-proofs-v1.md',D+'geometry/proofs-v1.md'])}
for i,(remaining,ev) in changes.items():
    qual[i]=dict(remaining_operand=remaining,additional_guards=['Later exact producer consumes only its declared local missing operand; all earlier literal receiver guards and historical statements are retained.'],additional_evidence_paths=ev)
    c=next(x for s,x in raw if x.get('local_input')==i)
    qual[c['id']]=dict(statement=remaining,remaining_operand=remaining,additional_guards=qual[i]['additional_guards'],additional_evidence_paths=ev)
qual['t375-native-uncentered-fine-grid-radial-power-square']=dict(remaining_operand='The actual physical C5 period marking is supplied by the separate marked comparison. Original Fermat/SNC/forcing, state/core and retained-choice comparisons remain pending; root admission is written mathematics with no installed native port.',additional_guards=['The later physical marking consumes that specific debt only; radial maps remain continuous real maps.'],additional_evidence_paths=[D+'geometry/proofs-v1.md'])
freeze(D+'root/explicit-root-whitelist-v1.json',dict(schema='ExplicitRootMathematicalWhitelist-v1',accepted_record_ids=[x['id'] for s,x in raw],candidate_sources=sources,authority_by_id=authority,operative_record_qualifications=qual,automatic_promotions=0,source_records_unchanged=True,broader_parents_closed=0))
pp=D+'review-publication/coverage-proposal-v1.json';p=read(pp)
assert p['root_adjudicated'] is False and len(p['rows'])==2144 and len(p['parent_rows'])==63 and len(p['source_action_rows'])==46
common=dict(root_adjudicated=True,original_parent_closed=False,broader_original_completion_test_satisfied=False,automatic_promotions=0,mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),qualification_refs=[pin(z) for z in corrections])
rows=[dict(common,commitment_id=x['commitment_id'],facet_id=x['facet_id'],full_engineering_binding_ref=ref(pp,'/rows/'+str(i),x),disposition='Substantive receiver-local construction, source investigation or prospective guard test; full literal contexts and original parent completion remain operative.') for i,x in enumerate(p['rows'])]
pr=[dict(common,commitment_id=x['commitment_id'],full_engineering_parent_ref=ref(pp,'/parent_rows/'+str(i),x),status='partial') for i,x in enumerate(p['parent_rows'])]
ar=[dict(common,global_source_inventory_index=x['global_source_inventory_index'],commitment_id=x['commitment_id'],full_engineering_source_action_ref=ref(pp,'/source_action_rows/'+str(i),x),original_action_closed=False,source_theorem_imported=False) for i,x in enumerate(p['source_action_rows'])]
freeze(D+'root/complete-receiver-coverage-v1.json',dict(schema='RootCompleteReceiverCoverage-v1',root_adjudicated=True,parents=63,operative_facets=516,bindings=2144,all_historical_context_occurrences=5077,source_actions=46,authored_facet_roles=666,engineering_proposal=pin(pp),rows=rows,parent_rows=pr,source_action_rows=ar,completed_local_input_bindings=10,full_context_reference_rule='Recursively resolve every pinned proposal row and each history hop in its own paired document namespace. Null convenience fields never erase full guards or original completion tests.',automatic_promotions=0))
completed=copy.deepcopy(read('campaign-code/theory374/root/local-debt-lifecycle-v1.json'))
mapping={'t374-frontier-minimum-invariant-integral-choice-entropy':['t375-minimum-invariant-unit-period-choice-entropy','t375-compact-ray-entropy-and-scalar-choice-dichotomy'],'t374-prospective-finite-native-face-Markov-period-rigidity':['t375-positive-native-all-puncture-period-Markov-rigidity'],'t374-prospective-native-semilinear-powers-full-Laurent-extension':['t375-native-positive-scalar-signed-semilinear-power','t375-native-scalar-twisted-four-extension-naturality','t375-native-scalar-three-higher-versus-H3'],'t374-frontier-free-radial-resolvent-sharper-Gamma-reset':['t375-analytic-free-sharp-normal-density','t375-analytic-sharp-all-positive-base-word-CP-floor','t375-analytic-earlier-whole-joint-reset'],'t374-prospective-seam-compatible-period-retaining-orbit-state':['t375-analytic-selected-matched-H1-orbit','t375-analytic-face-average-H1-L2-approximation']}
relations=[];counts={k:0 for k in mapping}
for i,row in enumerate(p['rows']):
    f=row['facet_id']
    if f not in mapping:continue
    counts[f]+=1
    oldctx=row['full_current_context_ref']
    binding=dict(commitment_id=row['commitment_id'],facet_id=f,status='completed-local-test',broader_parent_closed=False,full_original_binding_ref=ref(pp,'/rows/'+str(i),row),literal_old_completion_and_guard_context_ref=oldctx,new_scoped_producers=mapping[f],evidence=[pin(z) for z in reviews]+[pin(D+'root/mathematical-adjudication-v1.md')],remaining_comparison='All original broader parent tests and guarded remaining operands remain pending in the root-selected residual handoff; only the exact inherited local question is answered.')
    completed['completed_bindings'].append(binding)
    relations.append(dict(source=mapping[f][0],target=f,commitment_id=row['commitment_id'],evidence=binding['evidence']))
assert sorted(counts.values())==[4,5,5,6,6] and sum(counts.values())==26
completed.update(current_campaign='Theory375',new_exact_local_discharges=26,current_precise_facet_discharges=counts,root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'))
assert len(completed['completed_bindings'])==36
freeze(D+'root/local-debt-lifecycle-v1.json',completed)
freeze(D+'root/local-discharge-relations-v1.json',dict(rows=relations,all_broad_original_parents_pending=True,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-ADJUDICATED',scoped=len(authority),explicit_pending=len(raw)-len(authority),coverage=2144,new_local_bindings=26,historical_completed=36)))
