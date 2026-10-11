"""Advisory continuity merge only. Never mutates authoritative records."""
from pathlib import Path
import json,gzip,hashlib,collections
ROOT=Path(__file__).resolve().parents[3]; BASE=ROOT/'campaign-code/theory378'; OUT=Path(__file__).parent
cache={}; pins={}
def load(p):
 p=str(p)
 if p not in cache:
  raw=(ROOT/p).read_bytes(); pins[p]={'path':p,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}; cache[p]=json.loads(gzip.decompress(raw) if p.endswith('.gz') else raw)
 return cache[p]
def pin(p):
 p=str(p)
 if p not in pins:
  raw=(ROOT/p).read_bytes(); pins[p]={'path':p,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
 return pins[p]
def ref(p,ptr=''):return {'manifest':pin(p),'json_pointer':ptr,'full_record_preserved':True}
def out(name,value):
 p=OUT/name; raw=(json.dumps(value,indent=2,ensure_ascii=False,sort_keys=True)+'\n').encode()
 if p.suffix=='.gz':raw=gzip.compress(raw,mtime=0)
 p.write_bytes(raw)
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def at(x,p):
 for k in p.strip('/').split('/'):
  if k:x=x[int(k)] if isinstance(x,list) else x[k]
 return x
prefix='campaign-code/theory378/'
invp=prefix+'continuity-prep/generated/operative-inventory-v1.json'; inv=load(invp)
ctxp=prefix+'continuity-prep/generated/all-context-occurrences-v1.json'; contexts=load(ctxp)['contexts']
entries={(r['commitment_id'],r['facet_id']):(i,r) for i,r in enumerate(inv['incidences'])}
lane_specs={
 'geometry':('geometry/592-individual-binding-passes-v1.json.gz','bindings','geometry/200-individual-facet-passes-v1.json','facets'),
 'analytic':('analytic/actual-binding-probes-v1.json.gz',None,'analytic/actual-facet-probes-v1.json',None),
 'integral-history':('integral-history/all753-binding-passes-v1.json.gz','rows','integral-history/all260-facet-passes-v1.json.gz','rows')}
facets={}; bindings={}; rows=[]; structural=[]
for lane,(bp,bkey,fp,fkey) in lane_specs.items():
 bdoc=load(prefix+bp); br=bdoc[bkey] if bkey else bdoc; fdoc=load(prefix+fp); fr=fdoc[fkey] if fkey else fdoc
 facets[lane]={r['facet_id']:(i,r) for i,r in enumerate(fr)}; bindings[lane]={}
 for j,r in enumerate(br):
  k=(r['commitment_id'],r['facet_id']); idx,original=entries[k]; fi,f=facets[lane][k[1]]
  assert original['operative_assignment_required']; assert k not in bindings[lane]; bindings[lane][k]=j
  oldrefs=(r.get('all_context_refs') or r.get('full_inherited_binding',{}).get('all_context_refs'))
  assert oldrefs==[contexts[x] for x in original['context_indices']],k
  family=f.get('probe_family',f.get('actual_probe_id',f.get('receiver_comparison_group')))
  row={'commitment_id':k[0],'facet_id':k[1],'lane':lane,'inventory_index':idx,'inventory_ref':ref(invp,f'/incidences/{idx}'),'literal_original_and_all_current_contexts_retained':True,'all_context_indices':original['context_indices'],'context_index_document':pin(ctxp),'primary_binding_pass':ref(prefix+bp,('/'+bkey if bkey else '')+f'/{j}'),'primary_facet_pass':ref(prefix+fp,('/'+fkey if fkey else '')+f'/{fi}'),'shared_mathematical_family':family,'status':'ADVISORY-RECEIVER-PASS-ROOT-REVIEW-REQUIRED','supplemental_receiver_evidence':[],'review_qualifications':[],'broader_parent_closed':False,'facet_closed':False,'automatic_promotions':0}
  rows.append(row)
expected={k for k,(i,r) in entries.items() if r['operative_assignment_required']}; actual=[(r['commitment_id'],r['facet_id']) for r in rows]
assert len(actual)==len(set(actual))==2298 and set(actual)==expected
byfacet=collections.defaultdict(list)
for r in rows:byfacet[r['facet_id']].append(r)
geoqualp=prefix+'review-geometry/coverage-qualifications-v1.json'; anaqualp=prefix+'review-analytic/qualifications-v1.json'
for qp in [geoqualp,anaqualp]:
 for i,q in enumerate(load(qp)['qualifications']):
  for r in byfacet[q['facet_id']]:r['review_qualifications'].append(ref(qp,f'/qualifications/{i}'))
repairp=prefix+'review-geometry/coverage-repair-advisory-v1.json'
for i,q in enumerate(load(repairp)['rows']):
 for r in byfacet[q['facet_id']]:r['supplemental_receiver_evidence'] += [ref(repairp,f'/rows/{i}'),{'manifest':pin(prefix+'review-geometry/repair-proofs-v1.md'),'section':q['proof_section']}]
# Literal cross-line citations supplement shared families; none closes a parent.
cross={
 '370-frontier-certified-Gamma-normalization-DAG':('analytic/primary-proofs-v1.md','10. Literal Gamma normalization DAG and actual marked Nielsen follow-up'),
 't368-later-Nielsen-marked-connection-fullmetric-Gamma-intertwiner':('analytic/primary-proofs-v1.md','10. Literal Gamma normalization DAG and actual marked Nielsen follow-up'),
 't369-additive-bar-augmentation-fails-normal-group-trace-binding':('analytic/grouped-derivations-v1.md','t378-augmentation-versus-normal-state'),
 't376-analytic-unbounded-entangled-whole-jump-balance-remaining-original-receiver':('analytic/primary-proofs-v1.md','9. Same-reference entropy comparison from the cb producer; unrestricted unbounded endpoint remains'),
 'actual-contact-algebraic-compact-moment-carrier':('analytic/primary-proofs-v1.md','8. Selection tunes the contact crossover, but not its trace endpoint; fixed real contact carrier, original spin/response remains'),
 't361-complete-root-pair-graph-products':('analytic/primary-proofs-v1.md','8. Actual contact a2 substitution; target period/heat and integral image maps remain'),
 't361-full-rootcurve-product-family-obstruction':('analytic/primary-proofs-v1.md','8. Actual contact a2 substitution combined with geometry actual cubic liaison span closure'),
 't363-physical-root-conic-coprime-generation':('analytic/primary-proofs-v1.md','8. Actual contact curvature and integral lane addressed Laurent maps retain physical target debt')}
for fid,(p,section) in cross.items():
 for r in byfacet[fid]:r['supplemental_receiver_evidence'].append({'manifest':pin(prefix+p),'section':section})
# Cross-lane same-facet receiver tests and independent reviews.
for fid,rs in byfacet.items():
 if not any(r['review_qualifications'] for r in rs):continue
 for lane,fs in facets.items():
  if fid not in fs:continue
  i,f=fs[fid]; fp=lane_specs[lane][2]; key=lane_specs[lane][3]
  for r in rs:
   if r['lane']!=lane:r['supplemental_receiver_evidence'].append(ref(prefix+fp,('/'+key if key else '')+f'/{i}'))
degreeids=load(prefix+'review-analytic/degree7-qualified-operands-v1.json')
for q in degreeids:
 for r in byfacet[q['facet_id']]:r['supplemental_receiver_evidence'] += [{'manifest':pin(prefix+'root/degree7-original-law-proof-v1.md')},ref(prefix+'root/degree7-original-law-receipt-v1.json'),ref(prefix+'review-analytic/degree7-root-repair-review-v1.json')]
hole_defs={
 't372-frontier-symmetric-products-object-per-dimension':'Need an actual symmetric-product/Abel-Jacobi receiver test; CRP count and odd Hodge rank are only mismatched-producer tests.',
 't370-signed-M7-fixed-AST-cost-prototype':'Need literal typed AST, transition, guard and holdout test. Character Tor and generic service trajectories do not alone execute this AST.',
 '369-frontier-presentation-retained-choice-graph-metric-comparison':'Need original graph metric/density receiver reconciliation, beyond a changed rank3 metric degeneracy.',
 't370-derived-zero-cohomology-ghost':'Need derived ghost/solid receiver-specific probe, beyond a finite nonzero two-term specialization.'}
holes=[]
for fid,why in hole_defs.items():
 for r in byfacet[fid]:r['status']='PENDING-TARGETED-REPAIR-ROOT-MUST-RESOLVE'
 holes.append({'facet_id':fid,'commitment_ids':[r['commitment_id'] for r in byfacet[fid]],'reason':why,'kind':'coverage-evidence-hole-not-the-unfinished-mathematical-question','expected_repair_owner':'targeted-repairs','closed':False})
for fid,stem in [('t368-later-completed-Heisenberg-class3-augmentation-section-obstruction','Heisenberg-degree012'),('t368-surprise-character-power-square-derived-simple-probe','character-power-DGCA')]:
 for r in byfacet[fid]:
  r['supplemental_receiver_evidence'] += [ref(prefix+f'review-integral/{stem}-request.json'),ref(prefix+f'review-integral/{stem}-dispatch-v1.json')]
  r['literal_review_probe_status']='Search dispatch frozen; reviewer receiver-local mathematical receipt still required before crediting this literal new probe. Primary changed-producer rejection remains available.'
# All source actions, retaining literal source provenance by exact references.
action_specs={'geometry':('geometry/12-literal-source-action-passes-v1.json','actions','inventory_ordinal'),'analytic':('analytic/actual-source-action-probes-v1.json',None,'global_inventory_ordinal'),'integral-history':('integral-history/all22-source-action-probes-v1.json.gz',None,'ordinal')}
actions=[]
for lane,(p,key,ordkey) in action_specs.items():
 d=load(prefix+p); rs=d[key] if key else d
 for i,r in enumerate(rs):actions.append({'inventory_ordinal':r[ordkey],'commitment_id':r['commitment_id'],'lane':lane,'exact_action_and_probe':ref(prefix+p,('/'+key if key else '')+f'/{i}'),'all_source_anchors_retained':True,'broader_parent_closed':False,'root_adjudicated':False})
assert sorted(r['inventory_ordinal'] for r in actions)==list(range(46))
# Preserve all 86 finished local inputs; never turn them into replay obligations.
comp_specs={'geometry':('geometry/50-completed-input-receipt-v1.json','completed_inputs'),'analytic':('analytic/completed-input-audit-v1.json',None),'integral-history':('integral-history/all19-completed-input-uses-v1.json.gz','rows')}; completed=[]
for lane,(p,key) in comp_specs.items():
 d=load(prefix+p); rs=d[key] if key else d
 for i,r in enumerate(rs):
  z=r.get('literal_completed_input',r.get('full_completed_binding_and_lifecycle',r)); z=z.get('binding',z); k=(z['commitment_id'],z['facet_id']);assert entries[k][1]['completed_local_input_only'];completed.append({'commitment_id':k[0],'facet_id':k[1],'lane':lane,'completed_input_and_lifecycle_ref':ref(prefix+p,('/'+key if key else '')+f'/{i}'),'status':'COMPLETED-LOCAL-INPUT-PRESERVED','replay_required':False})
assert len(completed)==86 and len({(r['commitment_id'],r['facet_id']) for r in completed})==86
out('normalized-binding-coverage-draft-v1.json.gz',{'schema':'Theory378AdvisoryNormalizedCoverage-v1','root_adjudicated':False,'rows':rows,'automatic_promotions':0})
out('source-action-coverage-draft-v1.json',{'schema':'Theory378AdvisorySourceActionCoverage-v1','rows':sorted(actions,key=lambda r:r['inventory_ordinal']),'automatic_promotions':0})
out('completed-local-inputs-draft-v1.json',{'schema':'Theory378CompletedInputConservation-v1','rows':completed,'no_completed_theorem_reopened':True})
out('coverage-holes-draft-v1.json',{'schema':'Theory378AdvisoryCoverageHoles-v1','status':'TARGETED-REPAIRS-PENDING','holes':holes,'two_literal_review_receipts_also_pending':['Heisenberg-degree012','character-power-DGCA'],'unfinished_mathematics_not_a_coverage_hole':True,'automatic_promotions':0})
# Selected result residuals reuse existing literal bindings; manual receiver choices.
selectedp=prefix+'root/selected-records-draft-v1.json'; selected=load(selectedp)['records']
manual=[
 ['370-geometry-CM15-nonproduct-surface-rational-maps','371-geometry-CM15-complete-saturated-exceptional-cycle-family','t372-frontier-CM15-full-H4-cross-piece-Z5-gluing'],
 ['t365-standing-target-literal-operand-question','t368-geometry-affine-V-positive-Chow-vanishing-residual'],
 ['t376-CM19-one-nontautological-proper-seed-question','t375-CM19-proper-elliptic-cross-cycle-producer-question'],
 ['t369-actual-ruled-surface-full-weight5-jet-and-ramification','t368-later-actual-ruled-surface-nonlinear-third-jet-quotient'],
 ['t367-Hermitian-full-numerical-saturation','t361-full2540-retained-complement-fibre','t365-standing-target-literal-operand-question'],
 ['t367-native-moment-receiver-composition','t365-closed-periodic-moment-Floer-question'],
 [],[],[],[],[],[],[],
 ['t376-retained-Gamma-Poisson-chart-metric-fibres-remaining-operand','t376-analytic-cusp-exact-Gamma-Poisson-physical-law-remaining-original-receiver'],
 ['t369-actual-original81-Gamma-jump-entropy-defect','t366-order-bound-native-entropy-interface'],
 ['t373-frontier-cusp-aware-Euler-Gamma-finite-atom-adapter','t372-frontier-analytic-practical-whole-clock-Gamma-evaluator'],
 ['370-frontier-certified-Gamma-normalization-DAG','t371-frontier-practical-whole-clock-Gamma-normalization-evaluator','t365-log-analytic-Mellin-effective-evaluator-question'],
 ['t368-Gamma-L2-allorder-difference-domain','t376-analytic-unbounded-entangled-whole-jump-balance-remaining-original-receiver'],
 ['t363-selected-gamma-original-clock-laws','t364-original-clock-dirichlet-gamma-realization'],
 ['t373-frontier-positive512Gamma-whole-inversehalf-original-comparison','t366-effective-actual-literal-Mellin'],
 ['t376-analytic-contact-conditioned-full-label-TV-remaining-original-receiver','t376-analytic-contact-full-local-tensor-constructor-remaining-original-receiver'],
 [],[],[]]
residuals=[]
for i,r in enumerate(selected):
 wants=r.get('watched_facets') or manual[i]; candidates=[]
 for fid in wants:
  # Prefix fallback only for the two explicitly broad manual selectors; flags disclose it.
  for (cid,actualfid),(idx,e) in entries.items():
   if cid in r['parents'] and e['operative_assignment_required'] and (actualfid==fid or (fid in ('t376-cubic329','integral','retained') and fid.lower() in actualfid.lower())):
    candidates.append({'commitment_id':cid,'facet_id':actualfid,'inventory_ref':ref(invp,f'/incidences/{idx}'),'latest_literal_receiver_ref':e['latest_context_ref']})
 if not candidates:
  # Parent is still a persistent commitment, even if no narrow facet name was selected.
  fallback=True
 else:fallback=False
 residuals.append({'record_id':r['id'],'selected_record_ref':ref(selectedp,f'/records/{i}'),'remaining_operand_verbatim':r['remaining_operand'],'proposed_existing_binding_targets':candidates,'broader_existing_parent_targets':r['parents'],'narrow_facet_target_requires_root_selection':fallback,'create_new_companion':False,'create_new_parent':False,'all_original_guards_and_historical_variants_remain':True,'proposed_local_completion':{'statement':r['statement'],'scope':'Only the stated receiver-local theorem/checker instance, with every guard in the selected record; root must admit it. No broader facet or parent closes.','guards_ref':ref(selectedp,f'/records/{i}/guards'),'authority':r.get('authority',r.get('authority_class'))},'root_adjudicated':False})
out('24-residual-reuse-targets-draft-v1.json',{'schema':'Theory378AdvisoryResidualReuse-v1','records':residuals,'automatic_companions':0,'automatic_promotions':0})
# Literal scope conservation compares all original question values; metadata additions are explicit.
scopep=prefix+'execution-scope-v1.json'; scope=load(scopep); prep=load(prefix+'continuity-prep/opening-scope-draft-v2.json'); previous=load('planning/after-theory377/scope-v1.json')
conservation={'schema':'Theory378AdvisoryScopeConservation-v1','scope':pin(scopep),'inventory':pin(invp),'question_count':len(scope['questions']),'opening_questions_equal_draft':scope['questions']==prep['questions'],'opening_questions_equal_predecessor':scope['questions']==previous['questions'],'questions_canonical_sha256':hashlib.sha256(canon(scope['questions'])).hexdigest(),'operative_bindings_exact_set':True,'operative_bindings':len(rows),'parents':len({r['commitment_id'] for r in rows}),'facets':len(byfacet),'historical_bindings':len(entries),'completed_local_inputs':len(completed),'context_occurrences':len(contexts),'literal_source_actions':len(actions),'lane_counts':{lane:{'bindings':len(bindings[lane]),'facets':len(facets[lane]),'primary_parents':len(load(prefix+f'continuity-prep/generated/assignment-{lane}-v1.json')['primary_parent_ids'])} for lane in lane_specs},'mathematical_shared_families_not_binding_count':True,'no_full_parent_closures':True,'automatic_promotions':0,'root_adjudicated':False,'coverage_status':'STRUCTURALLY-COMPLETE; FOUR TARGETED REPAIRS AND TWO LITERAL REVIEW RECEIPTS PENDING'}
assert conservation['opening_questions_equal_draft'] and conservation['opening_questions_equal_predecessor']
out('original-scope-conservation-v1.json',conservation)
out('evidence-pins-v1.json',{'schema':'Theory378AdvisoryIntegrationPins-v1','evidence':list(pins.values()),'automatic_promotions':0})
print(json.dumps(conservation,indent=2));print('Residual record count',len(residuals),'narrow target needs',sum(x['narrow_facet_target_requires_root_selection'] for x in residuals))
