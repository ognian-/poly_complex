"""Concrete root closure plan and complete successor handoff; no ledger install."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3]
P='campaign-code/theory437/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=(json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b,p
 f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b);return pin(p)
F=lambda p:pin(P+p)
opening=read(P+'continuity/execution-scope-v1.json')
advice=read(P+'continuity/advisory-continuity-plan-v1.json')
questions=copy.deepcopy(advice['new_questions'])
questions.append(read(P+'continuity/native-migration-registration-v1.json')['canonical_candidate'])
old_k='paper-detour-k3-correspondence-projector'
old_c='paper-detour-curved-octic-effective-cycles'
old_o='paper-detour-octic-orbit-lattice-marking'
new_k='paper-detour-k3-explicit-nikulin-abelian-bridge'
new_c='paper-detour-curved-octic-integral-descent-extension'
new_runtime='search-native-policy-migration-437'
for q in questions:
 if q['commitment_id']==new_k:
  q['origin'] += [F('k3-successor/manifest-v1.json'),F('review-math/successor-route-advisory-v1.md')]
  q['next_action']='Identify the now-explicit symplectic quotient as an abelian Kummer or distinguish it. Verify the Weierstrass fibre configuration, torsion-height bound and integral quotient index; then construct degree-three elliptic gluing, donor marking and field descent. Retain rank-jump guards.'
 if q['commitment_id']==new_c:
  q['origin'] += [F('root/curved/successor-probe-v1.json')]
  q['next_action']='Compare the marked rational plane with actual integral periods and the full cover/deck action. The fixed pair has Smith8,16 and unique basis denominator16; four central sheet classes sum to zero, so unweighted averaging is not a nonzero representative. Neither fact settles ambient integrality or arithmetic descent.'
effort=put(P+'root/effort-final-v1.json',dict(schema='Theory437FinalEffort-v1',actual_units=30,implementation_units=10,fraction=1/3,
 unit='Conservative estimated bounded substantive work units, not measured minutes',
 initial_reconciliation=F('root/effort-reconciliation-v1.json'),
 added_units=[dict(task='Two bounded successor probes',units=1,evidence=[F('k3-successor/manifest-v1.json'),F('root/curved/successor-probe-v1.json')]),
  dict(task='Concrete inherited native failure diagnosis',units=1,evidence=[F('review-runtime/native-policy-role-review-v1.json')]),
  dict(task='Narrow independent successor and current-qualification review',units=1,evidence=[F('review-math/successor-review-v1.json'),F('review-math/final-root-selection-review-v1.json')])],
 protected_numerator='Retain the earlier10 source-adapter units; do not claim extra protected credit for late diagnostics or companion probes.',
 administration_and_writing_excluded=True,automatic_promotions=0))
lanes=put(P+'root/campaign-lanes-final-v1.json',dict(schema='Theory437FinalLanes-v1',
 initial=F('root/campaign-lanes-v1.json'),blind=F('blind-halo/advisory-v1.json'),source_context=F('root/source-context-v1.json'),
 mathematical_review=F('review-math/final-root-selection-review-v1.json'),public_runtime=F('review-runtime/public-review-v2.json'),
 native_runtime='Inherited live-policy rejection; migration registered, no bypass or native success claim.',
 trajectory=dict(evaluation=F('root/trajectory-evaluation-v1.json'),successor_companions=F('review-math/successor-review-v1.json'),
  effective_lineages=3,independent_new_training_families=0,training=False,
  notes='The two new mathematical questions are descendants of existing families, not independent examples. Policy rejection is infrastructure abstention, not mathematical no-path evidence. No temporal/whole-lineage benchmark or learned superiority was scored.'),
 halo='All four clients received fresh blind sentinel passes. Hodge conditioned results admitted; the other three had no typed new trigger.',
 deferred='275 original broad commitments retain complete facets and watch changes. One newly diagnosed operational migration remains pending without execution credit.',
 formalization='No new Lean proof or native constructor; written proofs and separately callable exact services remain distinct.',automatic_promotions=0))
groups={g:[r['id'] for r in read(P+'root/selected-records-v1.json')['records'] if r['id'].startswith('t437-'+g+'-')] for g in ['octic','k3','curved']}
common=dict(atlas_publication=[pin('theory437-scoped-math-publication-v1.json'),F('root/current-addendum-v2.json')],
 root_adjudication=[F('root/mathematical-admission-v1.json'),F('root/current-addendum-v2.json'),F('review-math/final-root-selection-review-v1.json')])
def attempt(group,result,next_action,evidence,source,search,outcome='partial'):
 return dict(outcome=outcome,result=result,next_action=next_action,evidence=[pin(p) for p in evidence],
  atlas_disposition=dict(status='published',record_ids=groups[group]),
  revisit_triggers=['changed geometric producer or integral marking','new source theorem with verified receiver guards','explicit field/branch or policy change'],
  prospective_search=[pin(p) for p in search],source_mechanisms=[pin(p) for p in source],**common)
attempts={}
for cid,group in [(old_c,'curved'),(old_k,'k3'),(old_o,'octic')]:
 a=advice['original_predicate_advice'][cid]
 result={old_c:'Solved the prescribed smooth k=1 rational reconstruction: actual original coefficients, translated saturated ideal specifications and explicit rational coefficients for both named generators and every rational combination. The retained seed verifies containment/dimension/multiplicity and field/branch specialization. Theory296 existence remains an input.',
 old_k:'The actual reduced correspondence and Chow identities from435, literal quotient from436 and independently reviewed437 integral source execution now give a precise guarded contribution: index1, full lattices, all-Kummer/no-SI obstruction for S, and positive quotient-side bridge. Exact-source applicability is verified; explicit family/marking residuals are handed off rather than dropped.',
 old_o:'Proved ambient primitivity for the rank8 S orbit via actual Pham duals, complete arithmetic action and rational transfer descent, and cohomological zero of its unpermuted original projection. The rank36 residual ambient saturation, full arithmetic/marked comparison and integral Chow descent are still open.'}[cid]
 search={'curved':[P+'root/search/curved-v1.json'],'k3':[P+'k3/search/prospective-v1.json'],'octic':[P+'octic/question-freeze-v1.json',P+'octic/search/atlas-v1.json']}[group]
 source={'curved':[P+'root/curved/investigation-feedback-v1.json'],'k3':[P+'k3/investigation-feedback-v1.json',P+'k3/sources/manifest-v1.json'],'octic':[P+'octic/question-proposal-probe-feedback-v1.json',P+'octic/source-to-execution-v1.json']}[group]
 next_action=a['next_action']
 evidence=[p['path'] for p in a['evidence']]+[P+'review-runtime/public-review-v2.json']
 if cid==old_o:
  evidence.append(P+'review-math/unpermuted-review-v1.json')
  next_action='Apply the actual Pham pairing to the rank36 residual basis, whose field is Q(zeta8,c) with c²=zeta8+zeta8³. Determine ambient saturation and arithmetic/marked comparison; retain integral Chow descent, geometric continuation and the separate singular Segre/refined-intersection route. Do not reopen solved rank8 saturation or unpermuted zero projection.'
 row=attempt(group,result,next_action,evidence,source,search,a['recommended_outcome'])
 if row['outcome']=='closed':
  row['completion_test_addressed']=a['completion_test_addressed']
  row['residual_commitment_ids']=a['residual_commitment_ids']
 attempts[cid]=row
attempts[new_k]=attempt('k3',
 'A real initial pass constructs and independently verifies the actual symplectic involution iota, its eight fixed points and invariant-field quotient equation of degree2 for all smootha. The lattice theorem already supplies NS(A)=U(3) and degree3 elliptic gluing as an existence target. The explicit quotient has not been identified with that abelian Kummer.',
 next(q['next_action']for q in questions if q['commitment_id']==new_k),
 [P+'k3-successor/manifest-v1.json',P+'review-math/successor-review-v1.json',P+'review-math/successor-route-advisory-v1.md'],
 [P+'k3/sources/manifest-v1.json',P+'k3-successor/involution-derivation-v1.md'],
 [P+'k3/search/prospective-v1.json',P+'continuity/advisory-continuity-plan-v1.json'])
attempts[new_c]=attempt('curved',
 'The actual rational cycle inverse is available. A new exact probe computes Smith8,16 and index128 for the two named rational-class lattices; either basis target has unique pair coefficients of denominator16. The four actual central sheet classes sum to zero. These supply constraints for integral/descent work, without identifying the Betti lattice or the arithmetic deck action.',
 next(q['next_action']for q in questions if q['commitment_id']==new_c),
 [P+'root/curved/successor-probe-v1.json',P+'review-math/successor-review-v1.json'],
 [P+'root/curved/investigation-feedback-v1.json',P+'root/curved/marked-cycle-derivation-v1.md'],
 [P+'root/search/curved-v1.json',P+'continuity/advisory-continuity-plan-v1.json'])
active=[dict(commitment_id=cid,latest_result=attempts[cid]['result'],next_action=attempts[cid]['next_action'],
 facets=(next((q['facets'] for q in questions if q['commitment_id']==cid),advice['original_predicate_advice'][old_o]['remaining_facets'])),
 evidence=attempts[cid]['evidence']) for cid in [old_o,new_k,new_c]]
backlog=put('theory437-discovery-backlog-v1.json',dict(schema='Theory437PersistentFrontier-v1',
 primary_deliverable='searchable typed atlas',paper_detour=True,user_acceptance=False,active=active,
 closed_exact_questions=[dict(commitment_id=cid,original_completion_test=attempts[cid]['completion_test_addressed'],residual_commitment_ids=attempts[cid]['residual_commitment_ids'])for cid in [old_c,old_k]],
 original_deferred_count=275,original_deferred_ids=opening['deferred_commitment_ids'],original_watch_handoff=opening['inherited_deferred_watch_changes'],
 new_operational_deferred=questions[-1],total_deferred=276,
 complete_pending_view='campaign-code/theory437/continuity/staged-v1/successor-conservation-scope.json',
 successor_execution_view='campaign-code/theory437/continuity/staged-v1/successor-execution-scope.json',
 inherited_full_return_scope=opening['inherited_complete_scope'],return_condition=opening['return_condition'],
 source_to_execution_budget=effort,trajectory=F('root/trajectory-evaluation-v1.json'),
 novelty='Exact bounded comparisons, not an exhaustive priority claim. Paper remains subject to further review and user satisfaction.',
 automatic_promotions=0))
plan=dict(schema='Theory437DetourClosureRootPlan-v1',adjudicated_by='root',approved=True,template_only=False,automatic_promotions=0,
 opening_scope=F('continuity/execution-scope-v1.json'),expected_manifest=opening['opening_prefix']['manifest'],successor_scope_id='theory438-paper-detour',
 new_questions=questions,
 change=dict(reason='Actual ambient, marked and integral quotient producers answer two exact questions and expose explicit successor facets; the native live-policy failure is retained separately.',
  changes=dict(lines=['hodge','compiler','geometric-compiler','literature','search'],inputs=[r['id'] for r in read(P+'root/selected-records-v1.json')['records']],commitment_ids=list(attempts)+[new_runtime]),
  evidence=[F('root/mathematical-admission-v1.json'),F('root/current-addendum-v2.json'),pin('theory437-scoped-math-publication-v1.json'),backlog]),
 attempts=attempts,paper_to_execution=dict(actual_units=30,implementation_units=10,rationale='Conservative final10/30 source-to-adapter effort; initial27 units plus two bounded successor probes, concrete native diagnosis and narrow review. No administration, writing or reading-alone credit.',administration_and_writing_excluded=True,evidence=[effort]),
 four_client_halo=[F('blind-halo/advisory-v1.json'),F('root/conditioned-halo-v1.json')],fresh_source_readers=[F('root/source-context-v1.json')],
 skeptical_review=[F('review-math/final-root-selection-review-v1.json'),F('review-math/paper-review-v2.json'),F('review-math/successor-review-v1.json'),F('review-runtime/public-review-v2.json')],
 trajectory_evaluation=[F('root/trajectory-evaluation-v1.json'),lanes])
put(P+'root/closure-plan-v1.json',plan)
print('Root plan: two exact closures, three registrations, five substantive attempts;275 original deferred plus one operational question.')
