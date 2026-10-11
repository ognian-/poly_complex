"""Explicit root mathematical decisions and complete inherited residual conservation."""
from pathlib import Path
from hashlib import sha256
import json,gzip,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory381/';O=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,ptr=''):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
reviews=[D+'review-geometry/review-v1.json',D+'review-geometry/review.md',D+'review-integral/review-v1.json',D+'review-integral/review.md',D+'review-analytic/review-v1.json',D+'review-analytic/fullreview.md',D+'review-runtime/review-v1.json',D+'review-runtime/public-installation/receipt-v1.json']
assert all((R/p).is_file() for p in reviews)
assert read(reviews[6])['status']=='PASS'
assert read(O+'service-review-decision-v1.json')['root_adjudicated']
note=(R/(O+'mathematical-adjudication-draft-v1.md')).read_text().replace('# Theory381 root mathematical adjudication draft','# Theory381 root mathematical adjudication')
a=note.index('The candidate packet');b=note.index('No broad original',a)
note=note[:a]+'Root admits27 receiver-local clauses after reading their complete proofs, sealed independent reviews and the public-runtime boundary checks. '+note[b:]
note=note.replace('Complete root coverage will preserve','Complete root coverage preserves')
freeze(O+'mathematical-adjudication-v1.md',note)
rs=copy.deepcopy(read(O+'selected-records-draft-v1.json')['records']);assert len(rs)==27
G={r['record_id']:r for r in read(reviews[0])['records']}
I={r['id']:r for k in ['primary_candidate_records','root_packet_qualification'] for r in read(reviews[2])[k]}
A={r['record_id']:r for r in read(reviews[4])['candidates']}
services={0:['CM11-divisor-lattice'],1:['CM11-etale-bar-homotopy'],11:['t381-cubical-ternary'],13:['t381-exterior-principal'],17:['t381-SL3-flag-building'],18:['rational-conditional-Gamma-bridge'],23:['original-damped-Stein-Gram'],25:['retained-lattice-flag-homotopy']}
for i,r in enumerate(rs):
 q=G.get(r['id'],I.get(r['id'],A.get(r['id'])));assert q,r['id']
 if i<10:
  authority='independently-reconstructed-receiver-local-with-explicit-geometric-imports'
  r['guards']+=q['mandatory_qualifications'];relevant=reviews[:2]
 elif i<18 or i>=25:
  authority=q['authority'];r['guards'].append(q['qualification']);relevant=reviews[2:4]
 else:
  authority=q['review_authority'];r['guards']+=q['guards'];relevant=reviews[4:6]
 r.update(authority_class=authority,authority=authority,root_adjudicated=True,root_adjudication_required=False,adjudicated_by='root',status='accepted-scoped-with-guards',callable_services=services.get(i,[]),root_mathematical_adjudication=pin(O+'mathematical-adjudication-v1.md'),authority_boundary='Only the stated receiver-local clause; no broader parent completion, native input or automatic composition follows.')
 r.pop('proposed_callable_services',None)
 r['evidence'] += [pin(p) for p in relevant]
 r.setdefault('title',r['id'][5:].replace('-',' '))
rs[6]['statement']='The actual genus-two exceptional curve has normal degree-2. Its proper ruled compactification has integral Gysin H1(E2)(-1) isomorphic to H3(X). In the auxiliary proper deformation-to-normal-cone family, central restriction of pullback is a maps to(a,a); canonical cohomological specialization sends(a,a) to a, and nearby monodromy is identity.'
rs[7]['title']='Ordered separating Poincare loci descend to one common unlabelled closure'
rs[7]['statement']='Over the ordered universal elliptic base, rigidified Poincare gluing gives the actual relative Picard product and two labelled dimension-three cycle loci with fibre pairings0,0,1. Their images in the unlabelled proper dimension-five receiver have one common CH2 closure, since component swap exchanges the loci. No pair of independent unlabelled closures is produced.'
rs[7]['remaining_operand']='Construct a genuinely distinct unlabelled cycle or a retained labelled/level receiver and its actual global pairing; complete the original6/15 target, nonseparating boundary, genus10 and prescribed universal comparisons.'
rs[8]['guards'].append('Primary parent corrected to discrete-lie-boundary-building. The integral-history rational spherical-building map is an actual new producer, while extended apartments, framing, scaled rays and original-group realization remain pending.')
rs[18]['guards'].append('For a simplex-only bounded observer the external failure fallback is g e1; zero fallback is valid only on the ambient nonnegative orthant. The CLI emits no fallback sample.')
rs[21]['guards'].append('Use canonical nonnegative CIR and Wright-Fisher processes; individual coordinates may hit faces when alpha_i<1, although the total radius stays positive for A>1.')
rs[24]['guards'].append('The full original f=t^3+t+1 signature already constructs the transported cubic and its jet terms. The12xy-only coefficient obstruction is a restricted-interface hostile and must not be carried as a missing full-signature cubic.')
selected=freeze(O+'selected-records-input-v1.json',dict(root_adjudicated=True,records=rs,automatic_promotions=0))
freeze(O+'reviewed-mathematics-freeze-v1.json',dict(root_adjudicated=True,selected=selected,reviews=[pin(p) for p in reviews],lane_advisories=[pin(D+p) for p in ['geometry/final-seal-v1.json','geometry/supplement-seal-v1.json','integral-history/primary-seal-v1.json','analytic/seal-v1.json','root/nygaard/primary-seal-v1.json']],automatic_promotions=0))
cv=read(D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz');rows=cv['rows']
gp=D+'review-geometry/coverage-family-review-v1.json';gqs={j:(i,q) for i,q in enumerate(read(gp)['families']) for j in q['binding_ordinals']}
ap=D+'review-analytic/coverage-family-qualifications-v1.json';aqs={q['family_id']:(i,q) for i,q in enumerate(read(ap)['families'])}
ip=D+'review-integral/coverage-family-qualifications-v1.json.gz';iqs={(q['commitment_id'],q['facet_id']):(i,q) for i,q in enumerate(read(ip)['binding_qualifications'])}
for r in rows:
 r['primary_advisory_application']=r.pop('actual_receiver_application');r.update(root_adjudicated=True,adjudicated_by='root',status='substantive-bounded-receiver-pass-with-retained-residual',independent_experiment_per_binding=False)
 lane=r['lane'];rp=D+'review-'+('integral' if lane=='integral-history' else lane)+'/review-v1.json';r['review_qualifications'].append(ref(rp))
 if lane=='geometry':
  j=int(r['primary_binding_pass']['json_pointer'].rsplit('/',1)[1]);i,q=gqs[j];r['review_qualifications'].append(ref(gp,'/families/'+str(i)));r['authoritative_application_qualification']=q['mandatory_qualifications']
 elif lane=='analytic':
  i,q=aqs[r['shared_mathematical_family']];r['review_qualifications'].append(ref(ap,'/families/'+str(i)));r['current_residual']=q['retained_residual'];r['authoritative_application_qualification']=q['theorem_application_guards']
 else:
  i,q=iqs[r['commitment_id'],r['facet_id']];r['review_qualifications'].append(ref(ip,'/binding_qualifications/'+str(i)));r['authoritative_application_qualification']=q['qualification']
 if r['facet_id'] in ('t370-derived-zero-cohomology-ghost','t369-nonsplit-finite-filtered-minor-specialization','t371-finite-DVR-to-actual-prismatic-tower','t367-projective-all-finite-higher-Nygaard','t368-fixed-projective-Witt-coefficient-limit','369-frontier-CM11-physical-marking-and-target-bridge'):
  r['supplemental_receiver_evidence'] += [ref(O+'nygaard/proof-v1.md'),ref(D+'review-integral/review.md')]
  r['root_supplemental_next_action']='Consume actual CM11 bar homotopies with explicit coefficient flags and the new simultaneous-lattice solver; construct the missing geometric Nygaard/Frobenius identification separately. Consume the proven projective iteration-s solid limit and finite-perfect exchange as inputs; test a genuinely nonsplit geometric tower or a new coefficient/base-change guard. Theory367 all finite cuts and Theory368 fixed-r,s coefficient completion remain completed inputs.'
coverage=freeze(O+'complete-receiver-coverage-v1.json',dict(root_adjudicated=True,adjudicated_by='root',bindings=len(rows),facets=557,parents=63,source_actions=46,lane_family_counts=cv['counts'],independent_math_families_not_binding_count=True,rows=rows,source_action_reviews=[pin(gp),pin(ap),pin(ip),pin(D+'review-integral/source-review-v1.json'),pin(D+'continuity-integration/source-action-coverage-draft-v1.json')],all_literal_source_actions_partial=True,automatic_promotions=0))
inv=read(D+'continuity-prep/generated/operative-inventory-v1.json')['incidences'];op={(r['commitment_id'],r['facet_id']) for r in inv if r['operative_assignment_required']};targets={}
for r in rs:
 bs=[dict(commitment_id=c,facet_id=f) for c,f in sorted(op) if c in r['parents'] and f in r['watched_facets']];assert bs,r['id'];used={b['commitment_id'] for b in bs}
 gs=[dict(commitment_id=c,question_guard=r['remaining_operand'],reason='Original broad adapter retained without fabricating a duplicate narrow facet.') for c in r['parents'] if c not in used]
 targets[r['id']]=dict(candidate_parents=r['parents'],existing_bindings=bs,cross_line_guard_bindings=[],parent_question_guards=gs,completed_subtests=[r['statement']],literal_remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],remaining_operands=[dict(existing_bindings=bs,remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'])],disposition='enrich-existing-residuals-with-completed-clause-annotations',qualifications=r['guards'],new_pending_records=[],whole_facet_closure_inferred=False,full_parent_closed=False,automatic_promotions=0)
res=freeze(O+'root-residual-decisions-v1.json',dict(schema='RootReceiverResidualDecisions-v1',root_adjudicated=True,adjudicated_by='root',selected=selected,residual_targets=targets,new_whole_binding_closures=0,automatic_promotions=0))
freeze(O+'residual-handoff-v1.json',dict(all_original_parents_pending=True,automatic_promotions=0,literal_residual_reuse_not_question_omission=True,standalone_pending=[],rows=[dict(scoped_record=i,root_residual_decision=res,root_manual_disposition=True,**v) for i,v in targets.items()]))
old=read('campaign-code/theory380/root/local-debt-lifecycle-v1.json');clauses=[dict(record_id=i,existing_bindings=v['existing_bindings'],completed=v['completed_subtests'],remaining=v['literal_remaining_operand'],whole_binding_closed=False) for i,v in targets.items()]
freeze(O+'local-debt-lifecycle-v1.json',dict(schema='BindingLocalDebtLifecycle-v1',adjudicated_by='root',current_campaign='Theory381',parent_lifecycle=pin('campaign-code/theory380/root/local-debt-lifecycle-v1.json'),completed_bindings=old['completed_bindings'],partial_completed_clauses=old['partial_completed_clauses']+clauses,partial_transitions=old['partial_transitions']+[res],new_exact_local_discharges=0,current_precise_facet_discharges={},new_completed_scoped_clauses=len(rs),root_mathematical_adjudication=pin(O+'mathematical-adjudication-v1.md'),all_broad_original_parents_pending=True,operative_exclusions_are_exact_completed_bindings=True,preserve_all_historical_contexts=True,automatic_promotions=0))
coords=read(O+'coordinate-specs-draft-v1.json');coords['root_adjudicated']=True;freeze(O+'coordinate-specs-v1.json',coords)
groups=[(41968,'CM11 actual integral divisors and geometric Frobenius cochains',[0,1]),(41969,'CM15 nonample obstruction and CM19 Jacobian factor producer',[2,3,9]),(41970,'Actual circle response and proper supported geometry',[4,5,6,7]),(41971,'Original Work2 signed chambers and integral higher relations',[10,11,12,13,14]),(41972,'Initialized EML obstruction and full-signature geometric jets',[15,24]),(41973,'Integral contact subgroup and arithmetic flag correspondence',[8,16,17]),(41974,'Conditional rational Gamma and original damped Mellin observers',[18,23]),(41975,'Original entropy, two-sided CP comparison and retained radial spectra',[19,20,21,22]),(41976,'Simultaneous flagged homotopies and solid Nygaard iteration limits',[25,26])]
families={r['id']:r['id'][5:] for r in rs}
families[rs[1]['id']]=families[rs[0]['id']];families[rs[25]['id']]=families[rs[0]['id']]
families[rs[17]['id']]=families[rs[8]['id']];families[rs[12]['id']]=families[rs[10]['id']]
phasepaths=['geometry/before-search-v1.json','geometry/question-proposal-probe-feedback-v1.json','geometry/primary-source-reads-v1.json','integral-history/before-construction-question-freeze-v1.json','integral-history/after-discovery-search-feedback-v1.json','analytic/questions-frozen-v1.json','analytic/question-proposal-probe-feedback-v1.json','analytic/new-source-exposure-v1.json','root/nygaard/source-and-proposal-v1.json','root/nygaard/historical-source-feedback-v1.json','root/nygaard/cm11-before-quotient-probe-v1.json']
assert all((R/(D+p)).is_file() for p in phasepaths)
freeze(O+'record-assembly-input-v1.json',dict(root_adjudicated=True,automatic_promotions=0,work_groups=[dict(number=n,title=t,record_ids=[rs[i]['id'] for i in inds]) for n,t,inds in groups],families=families,source_context=dict(phase_evidence=[pin(D+p) for p in phasepaths],source_before_constructor_qualification='Fresh blind packet frozen before source lanes; prospective questions, retrieval, proposals and later cross-line feedback remain distinct. Scoped source imports, not whole-paper certification.',after_feedback_retained=True,literal_source_actions=46,paper_execution_effort_receipt=O+'paper-execution-effort-reconciliation-v1.json'),halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,conditioned=[pin(D+p) for p in ['geometry/conditioned-halo-v1.json','analytic/conditioned-halo-v1.json','review-geometry/review-v1.json','review-integral/review-v1.json','review-analytic/review-v1.json']],original_ASTs_unchanged=True,root_conclusions=['Hodge: CM11 actual integral divisor classes and geometric cochain homotopies improve the compiler; CM19 gains an actual Jacobian factor. CM15 newH1 still has zero exceptional cup and cubic329 lacks an isotropic divisor; exceptional cycle targets stay open.','Categorical Kahler: original diagonal-circle correspondence, topology, disks and a source-qualified bounding cochain advance the actual carrier; disk counts, quilt/continuation and supported categorical comparison remain.','Discrete Lie: actualSL3 index7 cocycles and equivariant rational spherical-building flags join the contact index3 subgroup and rational weight8 fillers. Extended apartments, framing, scaled rays and original group/native realization remain.','Condensed perfectoid: simultaneous full-lattice homotopy correction consumes an actual CM11 comparison quotient, while projective iteration-s holim and finite-perfect solid tensor exchange are proved with explicit imports. Missing nonsplit prismatic realization and Ainf base-change exchange stay separate.'],blind_native_no_path_bound='Fresh source-free four-client sentinel packet; no native427/439 change or trigger for replay of15 empty-given selectors. Any no-path result is bounded by its frozen receiver slice, grammar, policy and budget.')))
freeze(O+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=27,coordinate_count=27,work_count=9,first_work_number=41968,new_checked_services=8,new_native_rules=0,new_native_interfaces=0))
print(json.dumps(dict(status='ROOT-INPUTS-FROZEN',records=27,bindings=len(rows),source_actions=46,whole_bindings_closed=0)))
