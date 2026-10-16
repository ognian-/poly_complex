from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,importlib.util,datetime
D=Path(__file__).parent
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
 b=(json.dumps(x,indent=2)+'\n').encode();p=D/name
 if p.suffix=='.gz':p.write_bytes(gzip.compress(b,mtime=0))
 else:p.write_bytes(b)
def ref(p,ptr):return dict(manifest=pin(str(p)),json_pointer=ptr,full_record_preserved=True)
checked={}
def resolve(r):
 p=r['manifest'];assert pin(p['path'])==p,(p,pin(p['path']));x=read(p['path'])
 for bit in r['json_pointer'].split('/')[1:]:
  bit=bit.replace('~1','/').replace('~0','~');x=x[int(bit)]if isinstance(x,list)else x[bit]
 checked[(p['path'],r['json_pointer'])]=hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest();return x
sp=importlib.util.spec_from_file_location('materializer','campaign-code/theory425/opening-engineering/materialize_tests_v1.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
role=read('campaign-code/theory425/root/opening/role-geometry-v1.json');tests=m.materialize_role(role);ords=role['ordinal_list'];assert [t['ordinal']for t in tests]==ords
# All original fields are inspected via recursive structural counts and canonical digests.
def shape(x):
 if isinstance(x,dict):return dict(kind='object',keys=list(x),leaves=sum(shape(v)['leaves']for v in x.values()))
 if isinstance(x,list):return dict(kind='array',length=len(x),leaves=sum(shape(v)['leaves']for v in x))
 return dict(kind=type(x).__name__,leaves=1)
save('materialized-opening-tests-v1.json.gz',dict(schema='Theory425GeometryExactOpeningTests-v1',tests=tests,role=pin('campaign-code/theory425/root/opening/role-geometry-v1.json'),automatic_promotions=0))
save('opening-field-inspection-v1.json',dict(rows=[dict(ordinal=t['ordinal'],fields={k:dict(shape(v),sha256=hashlib.sha256(json.dumps(v,sort_keys=True).encode()).hexdigest())for k,v in t.items()})for t in tests],automatic_promotions=0))
MP=D/'materialized-opening-tests-v1.json.gz';T={t['ordinal']:t for t in tests};M=read('campaign-code/theory424/geometry/family-results-v1.json')['test_families'];F={}
def add(k,result,remaining,guard,files,source=False,peer=False):
 F[k]=dict(result=result,remaining=remaining,falsifier=guard,evidence=[pin(str(D/f)if '/'not in f else f)for f in files],source_execution=source,peer_only=peer,full_parent_closed=False,root_adjudicated=False,automatic_promotions=0)
add('a5','Actual original A5 target integral Cech F,V are computed modulo3^98 with proved tail bound, cup similitude and elementary divisor valuations0,0,1,1.','Actual original six-form AS3 F,V at precision98, selection among20475 normal coefficients, comparison Smith/kernel/saturation and polarized/filtered/original95 maps.','Target operators do not select the AS3 coefficient or produce the comparison.',['high-precision-FV-output-v1.json'],True)
add('hermitian','Actual original J7 target integral Cech F,V are computed modulo3^75 with proved tail bound, cup similitude and valuations0,0,0,1,1,1.','Actual AS3 six-form matching precision75, selection among18564 candidates, O-action, comparison Smith/saturation/polarization and original95/delta7 maps.','J7 remains distinct from A5,C11 and the original marked receivers.',['high-precision-FV-output-v1.json'],True)
add('c11','Over W2(F9), both semilinear coefficient systems have six-dimensional mod3 kernels and rank6 Bocksteins; no nonzero residue map lifts, while Hommod9 has cardinal3^12 and exponent3.','Other coefficient extensions/higher lengths, derived or altered-F compatibility, original filtered/PD/syntomic/95 and state interfaces.','Extension degree2 and Witt length2 only; Hommod9 is not zero.',['C11-unramified2-output-v1.json'],True)
add('w','The same W now has exact three-chart puncture Koszul cocycles, dual Hom precomposition and all four-coordinate Atiyah frame/dlog identities, checked at m2,3 and hostile m4.','Actual algebraic cover including conductor and eight double points, restrictions to this puncture, global Cech Ext/d2, all16 semiregularity directions and original markings.','The three opens still omit V(r,v); completed409 stalks and424 doubles are inputs.',['same-W-triple-output-v1.json'],True)
add('conductor','The actual central graph line bundle now has9 convergent analytic theta basis sections,36/729 power bases, exact characteristic and a Heisenberg translation pair. The node boundary can be rigidified, but old nonreduced local flatness is zero-credit input.','Arbitrary conductor translation, multiplication constants, expanded algebraic ideals, effective-section coordinates, global coherent/sheaf-stack/cusp descent and original15/6/134/Work2 maps.','Analytic basis is not expanded Weierstrass equations, rational descent or a global moduli equivalence.',['central-theta-basis-output-v1.json','bounded-followups-output-v1.json'],True)
add('moment','On unchanged l1..l6 over Q(g), explicit l7 satisfies all198 canonical patterns and thus279936 ordered identities;56 canonical obstructions require the new operation.','Arity8+, integral/divided or modified g0 operations and actual Floer brane/quilt/Novikov/physical insertion adapters.','No integral or cyclic perfect pairing hypothesis is supplied by rational Hom contraction.',['moment-arity7-output-v1.json'],True)
add('cm19','Actual nonsplit F37^2/F37^4 counts exclude all four remaining quadratic donors, closing only the232 height<=8 irreducible degree2 census.','Higher-degree/outside-height algebraic donors, actual correspondences, and original marked comparison.','All eight embeddings are tested; the finite donor census is not all algebraic lambda.',['CM19-nonsplit-output-v1.json'])
add('mixed','Across six original blocks0,1,2,3,64,65, all7072 linear multiples of442 degree5 generators have exact degree6 kernelzero.','Cross-block third/higher maps involving the remaining9030 generators, products, coupled polarization, compact134/Work2 and Picard0/Brauer.','No full third Betti number or full resolution follows from six blocks.',['mixed-cross-block-output-v1.json'])
add('cubic','Three changed paths to1+3a4=0 yield exact rank4 quadratic Grassmannian limits; their irrelevant-saturated schemes have Hilbert polynomial3t^2+2t+1.','Full-family flat-limit ideal, other charts and useful degree bounds, actual de Rham/cochain/period comparison.','Boundary quadratic limits alone do not prove a flat Hilbert-scheme extension.',['cubic-boundary-output-v1.json'])
add('conic','Restored principal phases for49/65,54/72,69/80 give certified512-bit near-zero resultants, exclude infinity, and isolate candidate t=-i sqrt2 with nonzero sheet derivative/common u2. Generic576-algebra divisibility failed and is not promoted.','Exact selected-component uncubed identities, actual local multiplicities, other intersections, full14-coefficient pencil and original period/topology marking.','Intervals containing zero are not zero proofs. No intersection length is asserted.',['conic-phase-interval-output-v2.json','conic-candidate-values-run-v1.log','conic-phase-run-v2.log'])
add('chow','All132 changed classes are matched in the1620 irreducible census and excluded from30 line-pair classes, proving unique irreducible supports but not equations.','Explicit support equations/places, moving-support transport/composition and full144 K3 geometric actions; original134/18/84/Picard0/Brauer and Chow comparisons.','Literal174 functions and312 fixed352-product witnesses are completed inputs. C49 order4 field map is not a K3 NS-action producer.',['orbit-irreducibility-output-v1.json','campaign-code/theory425/root/ns-geometric-comparison-v1.md'])
add('cm15','New nonsplit Picard-bundle candidates E_d tensor Theta^m still have c2 proportional to theta^2; exact d13..15,m0..2 cases reject this independent route to the12 exceptional supports.','Independent invariant cycles/correspondences reaching four transcendental H2 and eight211 supports with actual markings.','Rational cohomological GRR neither proves Chow vanishing nor excludes other cycles.',['bounded-followups-output-v1.json'],True)
add('cm11','A genuinely F3^10-defined norm-one Kummer function has uncancelled residues+/-1 on distinct conjugate divisors, so it is not compact unramified at any2-power level.','Successful extension-defined regulator cycles,55 cochain homotopies, D detector/preimages and marked state comparison.','Norm1 does not imply zero residues; this excludes one explicit function family only.',['bounded-followups-output-v1.json'])
add('pd','New smooth C11 semilinear-extension obstruction is compared to the current singular Witt/PD family without transferring either receiver hypothesis.','Actual smooth AS3 deck/cup/marking, positive Witt kernels/products, filtered PD/Nygaard/solid and original95 interfaces.','A singular e-adic PD family and smooth C11 crystals are different coefficient/domain receivers.',['C11-unramified2-output-v1.json','campaign-code/theory425/analytic/witt-pd-families-output-v1.json'],peer=True)
add('octic','Root now proves primitive rank900 monodromy image after inverting2; analytic changed multipliers and nonzero Haar commutator supply selected-form transport with original guards.','Full integral Smith2-primary defects, original24/Pham/native T comparison, transported algebraic class marking, strict-transform Chow and inverse cycles.','Selected-form multiplier is not full Gauss-Manin; localized primitivity does not select original markings or cycles.',['campaign-code/theory425/root/octic-localized-monodromy-v1.md','campaign-code/theory425/analytic/octic-transport-output-v1.json'],peer=True)
save('family-results-v1.json',dict(schema='Theory425GeometryFamilies-v1',families=F,test_families={str(o):M[str(o)]for o in ords},automatic_promotions=0,root_adjudicated=False))
FP=D/'family-results-v1.json'
def fr(k):return ref(FP,'/families/'+k)
def tr(o):return ref(MP,f'/tests/{ords.index(o)}')
records=[]
for o in ords:
 t=T[o];fs=M[str(o)];records.append(dict(id=f't425-geometry-{o:02d}',ordinal=o,lane='geometry',actual_receiver=t['actual_receiver'],statement=' '.join(F[k]['result']for k in fs),construction=' '.join(F[k]['result']for k in fs),family_ids=fs,evidence=list({p['path']:p for k in fs for p in F[k]['evidence']}.values()),proof=pin(str(D/'geometry-derivations-v1.md')),authority_class='written-proof-and-exact-computation-advisory',authority='written-proof-and-exact-computation-advisory',guards=t['current_qualified_guards']+[F[k]['falsifier']for k in fs],remaining_operand=' '.join(F[k]['remaining']for k in fs),next_exact_test=' '.join(F[k]['remaining']for k in fs),source_ids=t['source_action_ordinals'],parent_commitment_ids=t['missing_registered_producer']['registered_commitment_ids'],full_current_test=tr(o),completed_results_are_inputs=True,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,native_ports=0,native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0,root_adoption_required=True))
save('proposed-records-v1.json',dict(schema='Theory425GeometryProposedRecords-v1',records=records,automatic_promotions=0,root_adjudicated=False))
def rr(o):return ref(D/'proposed-records-v1.json',f'/records/{ords.index(o)}')
def comp(o,q):
 return dict(literal_receiver=T[o]['actual_receiver'],exact_question_or_argument_ref=q,current_family_probes=[fr(k)for k in M[str(o)]],receiver_local_attempt=[dict(family=k,construction_or_rejection=F[k]['result'],exact_guard=F[k]['falsifier'],precise_missing_producer=F[k]['remaining'])for k in M[str(o)]],exact_registered_producer=T[o]['missing_registered_producer'],comparison_rule='Only explicitly proved subclauses for this unchanged receiver are candidates for root adoption. All other literal hypotheses and original completion predicates survive. Source proximity and a donor result never replace an original map.',original_parent_closed=False,independent_execution_credit=0,root_adjudicated=False,automatic_promotions=0)
save('per-test-passes-v1.json',dict(schema='Theory425GeometryPerTestPasses-v1',rows=[dict(ordinal=o,opening_test=tr(o),record=rr(o),receiver_comparison=comp(o,ref(MP,f'/tests/{ords.index(o)}/next_exact_test')),all_original_completion_predicates_preserved=True)for o in ords],automatic_promotions=0))
# Resolve every exact consumer argument before creating its current qualified comparison.
source=[];discussion=[];literal_occ=[];additional=[];qualifications=[]
for t in tests:
 o=t['ordinal'];idx=ords.index(o)
 for j,x in enumerate(t['source_specific_consumer_followups']):
  q=x['current_result'];resolve(q);source.append(dict(source_id=x['source_id'],source_kind=x['source_kind'],consumer_test_ordinal=o,full_inherited_consumer=q,current_actual_receiver_pass=rr(o),receiver_comparison=comp(o,q),full_original_predicate_closed=False,independent_execution_credit=0))
 for j,q in enumerate(t['mandatory_discussion_consumer_followups']):
  x=resolve(q);discussion.append(dict(consumer_test_ordinal=o,persistent_question_id=x.get('persistent_question_id'),full_original_discussion=q,current_actual_receiver_pass=rr(o),receiver_comparison=comp(o,q),full_original_predicate_closed=False,independent_execution_credit=0))
 for j,q in enumerate(t['complete_literal_binding_obligations']):
  x=resolve(q);literal_occ.append(dict(consumer_test_ordinal=o,binding_index=x['binding_index'],commitment_id=x.get('commitment_id'),facet_id=x.get('facet_id'),all_context_indices=x.get('all_context_indices'),full_original_binding=q,current_actual_receiver_pass=rr(o),receiver_comparison=comp(o,q),full_original_predicate_closed=False,independent_execution_credit=0))
 for j,x in enumerate(t['additional_discovery_questions']):
  q=ref(MP,f'/tests/{idx}/additional_discovery_questions/{j}');additional.append(dict(discovery_id=x['id'],consumer_test_ordinal=o,full_additional_discovery=q,current_actual_receiver_pass=rr(o),receiver_comparison=comp(o,q),full_original_predicate_closed=False,independent_execution_credit=0))
 qualifications.append(dict(consumer_test_ordinal=o,current_operative_qualification=ref(MP,f'/tests/{idx}/current_operative_qualification'),mandatory_current_receiver_qualifications=ref(MP,f'/tests/{idx}/mandatory_current_receiver_qualifications'),all_current_guards=ref(MP,f'/tests/{idx}/current_qualified_guards'),current_actual_receiver_pass=rr(o),exact_updated_qualifications=[dict(family=k,result=F[k]['result'],guard=F[k]['falsifier'],remaining=F[k]['remaining'])for k in M[str(o)]],completed_inputs_not_reopened=True))
discovery=[]
for x in role['discovery_consumers']:
 q=x['complete_current_question'];resolve(q);o=x['consumer_test_ordinal'];discovery.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=o,complete_current_question=q,current_actual_receiver_pass=rr(o),receiver_comparison=comp(o,q),full_original_predicate_closed=False,independent_execution_credit=0))
# Opening mandatory binding universe includes historical ownership, not only test-listed occurrences.
lb=role['literal_bindings'];rp=lb['exact_routing_manifest'];routing=read(rp['path']);assert pin(rp['path'])==rp;byindex={x['binding_index']:(i,x)for i,x in enumerate(routing['rows'])};literal=[];bp=lb['exact_binding_manifest'];bindingrows=read(bp['path'])['rows'];fallback={x['binding_index']:(i,x)for i,x in enumerate(bindingrows)}
for bidx in lb['mandatory_literal_binding_indices']:
 i=bidx;x=bindingrows[i];q=ref(bp['path'],f'/rows/{i}');resolve(q)
 consumers=sorted({r['consumer_test_ordinal']for r in literal_occ if r['binding_index']==x['binding_index']})
 if not consumers:
  candidates=x.get('current_changed_producer_test_ordinals',x.get('current_changed_producer_ordinals',[]));consumers=[o for o in candidates if o in ords]
 # Exact watched contexts stay present even if current routing has no geometry primary occurrence.
 literal.append(dict(binding_index=x['binding_index'],current_array_index=bidx,commitment_id=x.get('commitment_id'),facet_id=x.get('facet_id'),full_original_binding=q,all_context_indices=x.get('all_context_indices'),current_geometry_consumers=consumers,receiver_comparisons=[comp(o,q)for o in consumers],no_geometry_primary_occurrence=not bool(consumers),watch_rule='Retain every inherited context and follow its exact registered producer; this lane does not close another owners original predicate.',full_original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
for name,rows in [('source-consumer-passes',source),('discussion-consumer-passes',discussion),('literal-consumer-occurrences',literal_occ),('literal-binding-passes',literal),('discovery-consumer-passes',discovery),('additional-discovery-passes',additional),('current-qualification-passes',qualifications)]:save(name+'-v1.json.gz',dict(schema='Theory425Geometry'+name,rows=rows,root_adjudicated=False,automatic_promotions=0))
# Preserve all inherited discovery followup occurrences separately, including historical exact questions.
inh=[]
for t in tests:
 for x in t['inherited_discovery_consumer_followups']:
  for key in ['current_result','exact_inherited_consumer_question']:
   if key in x:resolve(x[key])
  o=t['ordinal'];inh.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=o,inherited_followup=x,current_actual_receiver_pass=rr(o),receiver_comparison=comp(o,x.get('exact_inherited_consumer_question',x['current_result'])),full_original_predicate_closed=False,independent_execution_credit=0))
save('inherited-discovery-passes-v1.json.gz',dict(rows=inh,root_adjudicated=False,automatic_promotions=0))
coverage=dict(schema='Theory425GeometryContinuityCoverage-v1',status='PASS',ordinals=ords,tests=len(tests),all_original_fields_inspected=True,source_consumers=len(source),discussions=len(discussion),literal_occurrences=len(literal_occ),mandatory_literal_bindings=len(literal),unmatched_mandatory_bindings=[r['binding_index']for r in literal if not r['current_geometry_consumers']],current_discovery_consumers=len(discovery),inherited_discovery_occurrences=len(inh),additional_discovery_occurrences=len(additional),current_qualifications=len(qualifications),exact_resolved_reference_count=len(checked),reference_resolution_digests=[dict(path=p,json_pointer=q,body_sha256=h)for(p,q),h in checked.items()],all_original_predicates_preserved=True,broader_parents_closed=0,all15_broader_gates_remain=True,root_adjudicated=False,automatic_promotions=0)
# Historical peer-only ownership remains an explicit pending watched context, not an invented primary pass.
coverage['peer_only_owned_bindings']=lb['peer_only_owned_bindings']
save('continuity-coverage-v1.json',coverage)
print(json.dumps({k:v for k,v in coverage.items()if k!='reference_resolution_digests'},indent=2))
