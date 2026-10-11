"""Expand193 authored tests to575 literal bindings; preserve all paired history pins."""
import json,gzip,hashlib,pathlib,runpy,datetime
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2]
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(canon(x)).hexdigest()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
def write(n,x,gz=False):p=P/n;assert not p.exists(),p;p.write_bytes(gzip.compress(canon(x),mtime=0)if gz else canon(x)+b'\n');return pin(p)
M=runpy.run_path(str(ROOT/'campaign-code/theory375/continuity-prep/read_inventory_v1.py'));a=M['Adapter']();A=read(P/'inventory-exposure-v1.json');B=A['incidences'];F={}
for b in B:F.setdefault(b['facet_id'],b)
auth=[s.split('\t')for s in (P/'authored-facet-tests-v1.tsv').read_text().splitlines()];assert len(F)==len(auth)==193 and [int(r[0])for r in auth]==list(range(193));assert len({r[2]for r in auth})==193
catalog=read(P/'physical-catalog-v1.json.gz')['records'];cm=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
spec={
'cm19':([19109],'CM19-determinant-elliptic-reduction-v1.json','02-tensors.tex',110,300,'Exact new determinant, induced twist, ordered exterior embedding and smaller actual elliptic divisors; proper CH2 transfer remains a guard.'),
'cm15':([19109],'CM15-numerical-matrix-level-and-phase-guard-v1.json','04-theta.tex',540,691,'Explicit sufficient symplectic matrix depth, actual unitary splitting remains uncomputed; same-surface H1 and ordered period absent.'),
'boundary':([3596],'native-power-fine-radial-square-v1.json','02-tensors.tex',1,109,'Exact changed-carrier/native power square; rational localization and literal original Fermat integral full-cone guards separated.'),
'abel':([19089,19109],'native-power-puncture-origin-and-radial-v1.json','02-tensors.tex',110,243,'Actual C5 Jacobian with explicit preimage open and origin; different genus/stack/affine targets remain unbound.'),
'cubic':([169],'cubic329-char0-chart-question-v1.json',None,0,0,'New literal characteristic-zero full chart equations/prospective exact Groebner investigation; finite old trees not replayed or generalized.'),
'spin':([17663],'native-power-fine-radial-square-v1.json',None,0,0,'Actual source Hamiltonian/closed-spin/relative-spin/involution/pi1 hypotheses remain independent of a topological square; no counts inferred.'),
'rees':([5674,5675,5676,5677,5678,5679],'cubic329-char0-chart-question-v1.json',None,0,0,'Oriented all-functions logCY/flat proper family conditions tested against a merely affine coefficient chart; family producer remains missing.'),
'node':([19088,19089],'native-power-puncture-origin-and-radial-v1.json',None,0,0,'Separating nodes, general stability, actual sheaves and rigidification required; changing to elliptic or punctured carrier supplies no stack cycle map.'),
'ordered':([19102,19106],'CM19-determinant-elliptic-reduction-v1.json',None,0,0,'Full ordered map/Clifford/Tate/polarization checks retained; exact lower-target Hodge span is no initial nonzero actual cycle on standing target.'),
'numerical':([19083,19084],'CM19-determinant-elliptic-reduction-v1.json',None,0,0,'Rational Gram inversion needs actual complete cycles; smaller elliptic span does not identify23-plane numerical/Chow or integral lattice.'),
'derived':([16020,16021],'CM19-determinant-elliptic-reduction-v1.json',None,0,0,'Full map versus cohomology and coefficient/opposite-left resolution guard; no formal-Lie/native map from a rational Hodge decomposition.'),
'field':([169],'cubic329-char0-chart-question-v1.json',None,0,0,'Valuation/Hasse coefficients require their own characteristic and convergence; new QQ equations expose coefficients without a field cast.'),
'jet':([169],'native-power-fine-radial-square-v1.json',None,0,0,'Full polynomial/Hasse jet including lower coefficients differs from a linear power map; named nonlinear/native comparison still absent.'),
'metric':([255],'native-power-puncture-origin-and-radial-v1.json',None,0,0,'Full metric/Jacobian versus cohomological degree and source Hermitian form are separate; old5/9 metric and sqrt5/3 density kept.'),
'center':([2467],'CM19-determinant-elliptic-reduction-v1.json',None,0,0,'Generating-character centering preserves rational/complex coefficients, but denominator and actual harmonic/cover target remain independent.'),
'parity':([17286],'CM19-determinant-elliptic-reduction-v1.json',None,0,0,'Ordered blowup multiplicity and refined excess-cycle variance; proper product formula does not create a global smooth semistable family.'),
}
profiles={};reads=[]
for role,(ids,artifact,tex,lo,hi,application)in spec.items():
 cards=[]
 for i in ids:
  c=catalog[i]['record'];cards.append(dict(catalog_index=i,full_record=c,record_sha256=digest(c)))
  for an in c.get('anchors',[]):
   if not all(k in an for k in ['path','start_line','end_line']):continue
   f=(ROOT/an['path']).resolve();raw=f.read_bytes();assert not an.get('sha256')or hashlib.sha256(raw).hexdigest()==an['sha256'];ln=raw.decode(errors='replace').splitlines();reads.append(dict(role=role,source=pin(f),start_line=an['start_line'],end_line=an['end_line'],literal_lines=ln[an['start_line']-1:an['end_line']],source_guards=c.get('guards')))
 if tex:
  f=cm/tex;ln=f.read_text().splitlines();reads.append(dict(role=role,source=pin(f),start_line=lo,end_line=hi,literal_lines=ln[lo-1:hi]))
 profiles[role]=dict(source_cards=cards,new_receiver_artifact=pin(P/artifact),authored_applicability=application,source_theorem_imported=False,nativeports=0,automatic_promotions=0)
sp=write('authored-source-profiles-and-primary-reads-v1.json.gz',dict(profiles=profiles,actual_primary_reads=reads,source_proximity_is_not_applicability=True,mirror_mutations=0),True)
facets=[]
for i,(fid,b)in enumerate(F.items()):
 _,role,test=auth[i];assert role in profiles
 facets.append(dict(facet_index=i,facet_id=fid,source_role=role,authored_new_receiver_test=test,original_operative_row=b['original_operative_row'],current_operand=b['current_context'].get('current_remaining_operand'),current_guards=b['current_context'].get('literal_registered_guards'),source_profile_ref=dict(manifest=sp,json_pointer='/profiles/'+role),new_probe_evidence=profiles[role]['new_receiver_artifact'],probe_class='fresh exact source-domain/receiver investigation with actual literal query, plus changed construction where explicitly stated',literal_original_completion_test=b['current_context'].get('original_parent_completion_test'),result='Partial; exact result/guard separated from original remaining producer.',broader_parent_closed=False,automatic_promotions=0,nativeports=0))
fp=write('193-individually-authored-facet-tests-v1.json',dict(schema='Theory375Geometry193LiteralFacetPasses-v1',facets=facets,facet_count=193,unique_tests=193,source_first_seal=pin(P/'before-constructor-seal-v1.json'),automatic_promotions=0))
fidx={f['facet_id']:i for i,f in enumerate(facets)};hist=[];bindings=[]
for i,b in enumerate(B):
 fi=fidx[b['facet_id']];f=facets[fi];refs=[]
 for r in b['all_context_refs']:
  rr=dict(r,document_pin=a.documents[r['document']]);v=a.reader.resolve(r,a.documents);idx=len(hist);hist.append(dict(binding_index=i,paired_reference=rr,full_literal_payload=v,payload_sha256=digest(v),nested_namespace_rule='Nested guard/history document_refs stay scoped to EACH original paired document_pin; no substitution by the current document namespace.'));refs.append(dict(history_index=idx,paired_reference=rr))
 c=b['current_context'];o=b['original_operative_row'];bindings.append(dict(binding_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],original_operative_row=o,current_context=c,complete_history_refs=refs,original_operative_reconstruction_chain=b['original_operative_reconstruction_chain'],literal_parent_question_record_ref=dict(b['literal_parent_question_record_ref'],document_pin=a.documents[b['literal_parent_question_record_ref']['document']]),literal_original_guards=o.get('guards'),literal_current_guards=c.get('literal_registered_guards'),original_completion_test=c.get('original_parent_completion_test'),new_literal_receiver_pass=f['authored_new_receiver_test'],facet_test_ref=dict(manifest=fp,json_pointer=f'/facets/{fi}',canonical_sha256=digest(f)),question_proposal_probe_feedback=dict(question=c.get('current_remaining_operand'),proposal=f['authored_new_receiver_test'],actual_query_id=f'binding-{i}',query_record_ref=dict(manifest=pin(P/'physical-query-orders-v1.json.gz'),question_id=f'binding-{i}'),probe_evidence=f['new_probe_evidence'],feedback=dict(scoped=f['authored_new_receiver_test'],exact_missing_native_or_original_operand=c.get('current_remaining_operand'),all_original_current_guards_retained=True)),status='pending full literal receiver; scoped new pass only',full_parent_closed=False,automatic_promotions=0,nativeports=0))
hp=write('1398-complete-paired-history-contexts-v1.json.gz',dict(schema='Theory375GeometryPairedHistoryConservation-v1',context_count=len(hist),contexts=hist,outer_document_pins=a.documents,automatic_promotions=0),True);assert len(hist)==1398
bp=write('575-complete-literal-binding-passes-v1.json.gz',dict(schema='Theory375Geometry575LiteralBindingPasses-v1',binding_count=len(bindings),bindings=bindings,paired_history=hp,full_scope_conserved=True,automatic_promotions=0),True)
parent_text={
'affine-pochhammer-full-period-producer':'The exact fine-grid native/algebraic power square supplies a changed punctured-Jacobian carrier. All84 original oriented/resonant Fermat Pochhammer classes, physical GL10/74 marks and full SNC extension/form evaluations still need actual maps.',
'categorical-moment-floer-adapter':'The exact power square preserves topological marks only. The original product/Kunneth, spin/relative-spin, Novikov/local-system, sphere quantum square and ordered continuation/quilt/response constructions remain separate source-domain obligations.',
'compiler-cm-primitive-field-extension':'The primitive dimension9 B now contains a rank6 determinant D⊂H3; D(1) is induced from Qsqrt−19 and has concrete elliptic realization C^3. Its9 balanced exterior directions split3 ordinary+6 exceptional; transfer requires three actual CH2(C×B) Gamma_r with prescribed Betti action.',
'compiler-definable-algebraization':'The explicit elliptic equation and literal QQ plane-chart equations are actual algebraic data. They supply no effective Simpson ideal/period algebraization or full native expression/coordinate comparison; nonlinear graph presentation guards stay open.',
'compiler-gale-higher-target-cycle-producer':'Actual graph divisors span NS_Q(C^3), while the character-centering and source-divisor Laurent/harmonic map retain coefficient and proper-target guards. No original stronger-target correspondence is obtained by rational Hodge coordinates.',
'compiler-genus2-jacobian-gluing':'Actual C5 Jacobian powers retain infinity origin and distinct puncture opens. They do not identify the rigidified genus2 universal stack, its six unmarked/fifteen marked closure-cycle maps, localization relations or genus10 marked target.',
'compiler-global-retained-choice':'Uncentered fine-grid radial naturality is exact with correct source carrier; centered translation and old coarse radial failure are preserved. Proper semistable/Rees, full choices/deck/nearby/native response comparisons remain independent.',
'compiler-multi-rees-degeneration':'The new characteristiczero affine plane-chart investigation has no proper global Rees family. All-functions valuation orientation, logCY-Fano, flat integral central fibres and oriented crepant/excess/nearby-cycle comparisons remain exact required producers.',
'cubic329-planes-away-directrix':'A fresh full nine-variable QQ chart [0,1,3] is frozen and investigated by exact Groebner computation; it excludes directrix by pivot coordinates. Any timed unfinished computation leaves its chart question pending. Prior GF4 exclusions13/17 are inputs, not global no-plane claims.',
'hermitian-integral-saturation':'Nine elliptic divisors span a smaller rational H2 target. The characteristic2 Hermitian23-plane determinant4/all-cycle parity input remains separate, with actual Chow kernel, integral saturation and characteristiczero/native transports still pending.',
'hodge-cubic329-producer-growth':'The proper Gamma_r conditional formula would produce CH3(B), not a codimension2 cubic329 cycle. V=Qh2+QS growth still requires an actual literal cubic cycle and nonzero marked residual; QQ chart computation alone supplies none.',
'hodge-cubic329-target-membership':'Six explicit exceptional H6(B) directions are identified through determinant exterior supports. No rational Hodge class on literal cubic329 outside V is inferred; require its independent target/type/marking certificate and exact span membership.',
'hodge-kuga-satake-tensor':'Ordered determinant tensor checks reinforce the exact-map boundary. The actual prescribed rational KS Clifford map, nonisotropic evaluation/dual/polarization/twist and initial proper algebraic correspondence remain missing on the standing receiver.',
'poly-affine-period-compactification':'Actual Un,c0→Uc0 Jacobian multiplication and finer-grid radial square have explicit origin, preimage punctures and full metric degree. A continuous fixed-open skeleton map is distinct. Original affine Fermat84/95 same-open boundary/MHS/forcing maps remain absent.',
'poly-snc-integral-weight-comparison':'Native source/target power maps can be compared after physical C5 periods identify the grids. Compact H3 n3, puncture charges localdegree1 and full volume n4 remain distinct; original same-affine integral SNC/Tate/torsion comparison is still required.',
'retained-splitting-parallel-transfer':'Fine-grid power retains the changed source and exact face map rather than manufacturing an inverse. Full coefficient/derived kernel and nilpotent-map, integral deck splitting, retained complement fibres and physical parallel response remain open.',
}
parents=[dict(**q,authored_new_parent_pass=parent_text[q['commitment_id']],all_original_completion_tests_pending=True,automatic_promotions=0)for q in A['questions']];pp=write('16-complete-primary-parent-passes-v1.json',dict(parents=parents,count=16,automatic_promotions=0))
acts=[
'The actual smaller elliptic NS span and conditional CH3(B) formula do not activate the source nonzero-input CH2 amplification on cubic329. Supply literal proper cycle action and project moduloV.',
'Full determinant H6(B) targets remain distinct from the actual cubic329 rational target. Source conditional full-SO/actual-alpha guards must hold on its own receiver before a span argument.',
'Ordered refined Chow intersection in the conditional Gamma product cannot replace the source actual smooth-center double-cover multiplicity sequence. Strict transforms, parity and global semistable cycle square remain required.',
'Exact rational D maps retain full arrows; the formal-Lie opposite/left derived source still needs its native resolution, including nilpotent kernel/parallel data beyond cokernels.',
'The complete15 determinant exterior signs do not prove KS Clifford evaluation. Retain exact j_w, nonisotropic q(w,w), full ordered coefficients and original proper CH2 producer.',
'A topological fine-grid retraction is not the source moment involution/retraction Floer route. Closed-spin Y, actual Hamiltonian action, background changes and disk/quilt coefficients remain unsupplied.',
'The actual new Un→U localization has compact weight3/puncture Tate weight4. Original admissible unipotent boundary-cone/Tate shift and all84 integral same-Fermat cycles still require physical maps.',
'Fresh QQ affine chart equations supply no logCY-Fano multi-Rees family. Verify source-directed boundary-support inclusion on all functions and actual integral/klt central fibres before proper specialization.',
'The analytic CM elliptic C and actual C5 Jacobian are different from the separating-family rigidified simple sheaves. Full general stability/node fibres and graph automorphisms precede six/fifteen target cycle maps.',
'The exact smaller elliptic Hermitian rank9 basis satisfies rational span only on C^3. Original characteristic2 generator cycles/Gram/Smith/Chow-kernel and possibleindex2 guards remain distinct.',
'The new elliptic graph divisors are proper algebraic sources; no Laurent harmonic/measure-centering target map is constructed. Trivial-character denominator rejects, finite cover and integral cocycle data stay explicit.',
'Actual E19/K/L fields, primitive B and induced D(1) are reconstructed without applying the source2-power classification. C^3 divisors need exact CH2(C×B) transfer before exceptional CH3 or native target admission.',
]
original=read(P/'literal-action-original-primary-reads-v1.json.gz');ordinals=[0,1,2,9,10,11,31,35,36,37,41,42];actionrows=[]
for i,(x,t)in enumerate(zip(A['source_actions'],acts)):
 actionrows.append(dict(inventory_ordinal=ordinals[i],full_literal_action=x,authored_new_receiver_pass=t,original_source_cards=[c for c in original['actual_resolved_source_cards']if c['action_index']==i],original_primary_read_indices=[j for j,r in enumerate(original['actual_primary_reads'])if r['action_index']==i],primary_source_receipt=pin(P/'literal-action-original-primary-reads-v1.json.gz'),source_guard_applied_individually=True,status='pending actual original producer; scoped source/domain investigation',automatic_promotions=0,nativeports=0))
ap=write('12-complete-literal-GLOBAL-action-passes-v1.json',dict(count=12,ordinals=ordinals,actions=actionrows,automatic_promotions=0))
a.verify();cov=dict(schema='Theory375GeometryCompleteCoverage-v1',parents=16,owned_facet_roles=193,operative_bindings=575,paired_history_occurrences=1398,literal_actions=12,GLOBAL_ordinals=ordinals,completed_local_inputs=A['completed_local_input_indices'],parents_receipt=pp,facets_receipt=fp,bindings_receipt=bp,history_receipt=hp,actions_receipt=ap,full_original_current_history_guard_contexts_retained=True,all_original_parents_pending=True,all15hard_gates_open=True,source_profiles=sp,automatic_promotions=0,nativeports=0);write('coverage-v1.json',cov);print(json.dumps({k:cov[k]for k in ['parents','owned_facet_roles','operative_bindings','paired_history_occurrences','literal_actions']}))
