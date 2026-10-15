"""Current receiver-local comparisons for five root tests; no execution credit."""
from pathlib import Path
import ast,json,gzip,hashlib
D=Path(__file__).parent
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(p,x):
 body=json.dumps(x,indent=2)+'\n'
 if p.exists():assert p.read_text()==body,p
 else:p.write_text(body)
records={};routes={}
for sub in ['marking','octic']:
 p=D/sub/'proposed-records-v1.json'
 for i,r in enumerate(read(p)['records']):records[r['ordinal']]=r;routes[r['ordinal']]=ref(p,f'/records/{i}')
# Retain the manually classified historical questions, replacing every current
# mathematical comparison. The identifiers are exhaustive, not keyword guesses.
tree=ast.parse(Path('campaign-code/theory413/root/marking/prepare_consumers_v1.py').read_text())
groups=[ast.literal_eval(n.value.args[0])for n in tree.body if isinstance(n,ast.Expr)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Name)and n.value.func.id=='group']
old=ast.parse(Path('campaign-code/theory417/root/marking/prepare_consumers_v1.py').read_text())
extra={};source_groups={}
for n in old.body:
 if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ['extra','source_groups']:
  (extra if n.targets[0].id=='extra' else source_groups).update(ast.literal_eval(n.value))
 if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and isinstance(n.value.func.value,ast.Name) and n.value.func.attr=='update' and n.value.func.value.id in ['extra','source_groups']:
  (extra if n.value.func.value.id=='extra' else source_groups).update(ast.literal_eval(n.value.args[0]))
P=[
 (83,'The mixed quotient now has sixteen explicit projective sections and an actual closed immersion in P15, with positive dual polarization -4E^-1. Root full restricted-preimage H2=(C2)^4 is an independent original integral operand. Neither identifies the coupled fivefold or its requested H1 marking.','Construct the actual coupled marked comparison and geometric cellular/cup/deRham maps; do not replace its polarization by that of the mixed quotient.'),
 (88,'Full174 catalog functions and original312 fixed product witnesses remain inputs. The new degree896 octic ruled surface is an explicit non-CI construction with multiplicity-one direct push. The actual NS144-to-tau quotient functions supply a new base for testing family scalar transitions.','Construct scalar transition functions and general intermediate-support Chow composition; an explicit forward surface does not invert the original marked period functional.'),
 (83,'The central sign spectral sequence now computes the WHOLE restricted Q8-preimage H2 as(C2)^4 using the actual lifted presentation. Current integral Catalan arities5/6 and signed strands20/21 add independent higher-coherence inputs.','Full120 module extension, coefficient-one nonsplitting, original signedF3/F3d and higher geometric cochain/cup/deRham comparisons remain. The restricted H2 result does not establish those interfaces.'),
 (83,'The exact octic isogeny extends the old jet to rational functions; the marked conic inverse remains a separate exact-input construction. Symplectic conjugates of the octic degree6 map have unbounded entries, so degree and differential alone cannot bound original marked reconstruction height.','Supply the actual Pham/Betti marking and analytic error-to-height bounds; NS-cover periods and a finite-degree isogeny alone do not supply surface periods.'),
 (88,'The actual K3 pencil retains its two proven I2 fibers. Three further original catalog pairs are subjected to exact common-field scheme intersection, distinguishing transverse I2 from a tangential III. No additional type is admitted before that computation and review finish.','Compute the remaining fiber parameters and components, generic Jacobian/torsor and descent; do not change the existing named index2 no-section guard.'),
 (89,'The actual two-conic coefficient cover now supplies rational s_minus and s_plus with cubes a-1 and a+1. This fixes a degree16 map to the tau cover and retains the initial phase pairs. It does not choose scalar normalizations of all174 principal functions along cover transitions.','Construct those scalar transitions and actual descent of catalog/product witnesses; preserve support and multiplicity in Chow composition.'),
 (89,'The quotient functions are computed in the original ordered coefficient-pair field and all144 label images are certified against the retained complex loops. Thus no auxiliary cube choice replaces the actual cover.','Ordered complex-to-finite-place maps, integral specialization and original134 comparison remain; certified complex branches do not constitute those maps.'),
 (89,'Actual rational quotient functions give the degree16 NS144-to-tau map and relative ramification96. The cover is genus49 while tau is genus1; quotienting its labels does not identify the transcendental rank4 local system.','Compute the component prime ideal and normalized boundary charts, then actual rank4 local monodromy at0/infinity and original18/84/134 marking.'),
 (88,'A new explicit non-CI degree896 octic target extends the forward construction domain beyond the smooth split-conic inverse. Exact containment, reduced source, direct multiplicity and non-CI proof are retained.','Prove an inverse criterion for a prescribed marked class, including non-CI degree/precision bounds; do not interpret a period annihilator as an ideal without verification.'),
 (83,'Current analytic work constructs a strictly positive state-preserving rank2 map BJ=(264/185)JG, retaining one nonconstant statistic; every positive time scale still excludes an injective map. Current Work2 nonuniform Gram has positive symplectic-square discriminant, obstructing a scalar compatible Hodge metric.','Faithful requested-state/clock, actual geometric marking and specified metric/phase bridges remain; a rank2 finite-state map is not the full geometric or cable action.'),
 (83,'The mixed quotient has an actual P15 embedding and a positive dual form of type(1,1,4). The earlier coupled fivefold polarization and index36 transfer remain different receivers.','Supply actual marked comparison with the original fivefold; mixed quotient sections and twisted Q8 cohomology cannot substitute for it.'),
 (89,'The concrete degree16 NS-cover quotient exposes ramification over0/infinity, while the target genus1 H1 remains distinct from the original surface transcendental rank4.','Construct the actual original rank4 period/local system and its integral18/84/134 gluing; finite NS monodromy cannot replace transcendental monodromy.'),
 (83,'The old affine-only quotient boundary is advanced to sixteen global sections, a closed immersion in P15, eight quadrics and384 cubic relations, and positive dual form. Generation of the full saturated ideal is not proved.','Determine full ideal generators and original coupled marking/family descent; low-degree relation counts alone do not prove ideal generation.'),
 (83,'Current CM11 compact Gysin maps and actual AS3 mod9 F/V provide separate characteristic3/cohomological donors; the requested complex genus2 level3 torsion divisor has a different receiver and place.','Construct the actual complementary genus2 torsion divisor with retained place and nonzero Weil pairing; neither AS3 F/V nor a finite kernel of another Jacobian supplies it.'),
 (83,'The coupled three Chern forms have positive wedge Gram2I3. On a same-oriented complex2torus they cannot all be(1,1), since H11 has signature(1,3); an opposite-orientation example shows why the orientation guard is essential.','Construct original geometric cochains and retained metric comparisons under the original orientation; do not discard a Chern class or reverse orientation silently.')]
response={}
for group,p in zip(groups,P):
 for sid in group:assert sid not in response;response[sid]=p
response.update({k:P[v]for k,v in extra.items()})
response.update({k:P[v]for k,v in {
 't417-full174-to-original312-Chow-witnesses':1,'t417-residual-period-conic-exact-domain':8,
 't417-actual-two-I2-fibers':4,'t417-Q8-twisted-zero-transgression-H2':2,
 't417-two-conic-NS144-cover-equations':7}.items()})
source_groups.update({'DFV2112.14818v2':8,'CPS2104.05576v1':8})
O={
 'finite':(77,'The actual source graph D and Fermat line now have explicit target ideal specifications. On the dense open, the inverse recovers both curve points and [C:D]=[X2:X5], proving direct push multiplicity one on each component. This is distinct from inverse class recovery by1/64.','Compute the original24 marked columns and exceptional corrections; extend through bad fibers without assuming simultaneous smooth resolution.'),
 'boundary':(79,'The exact moving isogeny replaces a finite jet but does not alter the old local multiplicity-eight ambient correction. The new unsigned degree896 surface, old degree16 complete intersection and degree-zero signed Tate combination are distinguished by exact degree.','Glue unrestricted ambient transition data and all24 original columns; neither an exact source graph nor degree comparison supplies those missing matrices.'),
 'period':(77,'The new source isogeny gives exact rational functions and a specified differential. Current marked-height counterexamples show that degree6 and that differential do not bound integral matrix entries under symplectic remarking.','Construct actual original marking and certified analytic-to-exact bounds; spectral state/cable or recorder data do not supply the geometric period operator.'),
 'signed':(79,'The64 actual Fermat-line images can be retained as signed surface recipes. Their cosine coefficient row and column sums vanish, cancelling both factor divisor classes at cycle level. Individual surface degree896 is not the degree16 complete intersection or the signed requested class.','Verify the original target cohomology vector and exceptional correction while retaining signed recipes; no rational equivalence or nonzero target class is inferred from formal cancellation.')}
for role,sub,ordinals in [('root-marking','marking',[83,88,89]),('root-octic','octic',[77,79])]:
 rp=D/'opening'/f'{role}-portfolio-v1.json';roledata=read(rp);rows=[]
 expected={x['discovery_id']for x in roledata['complete_current_discovery_consumers']}
 if role=='root-marking':assert set(response)==expected,(expected-set(response),set(response)-expected)
 for q in roledata['complete_current_discovery_consumers']:
  if role=='root-marking':producer,probe,debt=response[q['discovery_id']]
  else:
   sid=q['discovery_id']
   if sid in ['t403-integral-signed-cycle-ambient-Fold-rewrite','t403-retained-signed-cycle-constructor']:group='signed'
   elif sid in ['t403-integral-actual-compact-period-cup-square','t407-original134-compatible-family-transport','t413-blind-digital-atomicity-continuous-law-guard','t414-blind-connected-recorder-actual-receiver-transport','t415-cable-equivalent-star-metric-original-state-comparison']:group='period'
   elif q['consumer_test_ordinal']==79 or any(w in sid for w in ['excess','rankdrop','overlap','zerocharts','toric','normal-cone','rank-drop']):group='boundary'
   else:group='finite'
   producer,probe,debt=O[group]
  n=q['consumer_test_ordinal'];rows.append(dict(discovery_id=q['discovery_id'],consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=routes[n],changed_producer=routes[producer],new_receiver_local_probe=probe,remaining_original_receiver_input=debt,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
 put(D/sub/'discovery-consumer-probes-v1.json',dict(schema='Theory418RootDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
 sp=roledata['complete_inputs']['source_consumer_probes']['path'];sources=[]
 for i,s in enumerate(read(sp)['rows']):
  n=s['consumer_test_ordinal']
  if n not in ordinals:continue
  if role=='root-marking':producer,probe,debt=P[source_groups[s['source_id']]]
  elif s['source_id']=='MS1908.03221v2':producer,probe,debt=O['finite'];probe+=' This implements forward source equations; the Movasati-Sertoz inverse criterion has not been proved on this target.'
  elif s['source_id']=='CPS2104.05576v1':producer,probe,debt=O['signed'];probe+=' The annihilator-ideal guard remains: no period-kernel generator is promoted to a cycle equation.'
  else:producer,probe,debt=O['boundary'];probe+=' The source-specific original receiver and branch remain pinned below.'
  sources.append(dict(consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=routes[n],changed_producer=routes[producer],new_receiver_local_probe=probe,remaining_marked_source_receiver_input=debt,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
 put(D/sub/'source-consumer-probes-v1.json',dict(schema='Theory418RootSourceConsumers-v1',rows=sources,automatic_promotions=0))
 bp=roledata['literal_binding_obligations']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
 facet={'t403-discussion-geometric-cochain-comparison':83,'t404-discussion-k3-eight-section-conic-realization':88,'t404-discussion-k3-original-marking-finite-matrix':89,'t403-discussion-fold-signed-representatives':79,'t403-discussion-octic-v1-effective-cycles':77}
 for i in roledata['literal_binding_obligations']['mandatory_literal_binding_indices']:
  b=bindings[i];n=facet[b['facet_id']]
  watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{i}'),consumer_test_ordinal=n,current_producer_records=[routes[n]],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],full_original_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
 put(D/sub/'consumer-handoff-v1.json',dict(schema='Theory418RootConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=dict(tests=len(ordinals),source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len(expected),watched_producer_bindings=len(watch)),opening_role=pin(rp),automatic_promotions=0,original_questions_preserved=True,qualification='Receiver-local comparisons share declared mathematical families; repeated propagation earns zero independent research credit. Full original predicates remain pending.'))
 ds=[]
 for q in roledata['mandatory_discussion_consumers']:
  n=q['consumer_test_ordinal'];ds.append(dict(**q,current_actual_receiver_pass=routes[n],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
 put(D/sub/'discussion-consumer-results-v1.json',dict(schema='Theory418RootDiscussionConsumers-v1',rows=ds,automatic_promotions=0))
 print(role,len(rows),len(sources),len(watch),len(ds))
