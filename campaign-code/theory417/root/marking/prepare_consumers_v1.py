"""Literal current receiver comparisons; propagation earns no research credit."""
from pathlib import Path
import ast,json,gzip,hashlib
D=Path(__file__).parent
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
rp='campaign-code/theory417/root/opening/root-marking-portfolio-v1.json';role=read(rp)
records={r['ordinal']:r for r in read(D/'proposed-records-v1.json')['records']}
def route(n):return ref(D/'proposed-records-v1.json',f'/records/{[83,88,89].index(n)}')
tree=ast.parse(Path('campaign-code/theory413/root/marking/prepare_consumers_v1.py').read_text())
groups=[ast.literal_eval(n.value.args[0])for n in tree.body if isinstance(n,ast.Expr)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Name)and n.value.func.id=='group']
passes=[(83,
  'The actual mixed quotient now has64 normal affine charts and an explicit multiplication table; descended4Theta has '
  'type(1,4,4) on that quotient. Actual Q8 H2=(C2)^4 and the central-lift argument compute the twisted Hom/transgression domain '
  'exactly. The Eplus period/cut-basis comparison is a separate declared geometric input.',
  'Projective gluing/dual map and original coupled fivefold type(1,1,2,6,24), original134/cochain/cup/deRham and actual Work2 '
  'marking remain. Twisted group cohomology is not an H1 map of abelian varieties.'),
 (88,
  'Sixty new exact rational-function DAGs complete the entire rank174 integral relation kernel of the actual192-divisor '
  'catalog:59 degree4 cofactors and one degree10 cofactor have certified nonzero minors and full geometric divisor proofs. The '
  'original312 product relations are now actually compiled as two copies of156 explicit originaldivisor functions on the exact '
  'fixed352 receiver, with witnesses onS×F1 orS×F2 and basis degreebounds22..527. Separately the exact marked classC0+C3-C116 '
  'reconstructs a new smoothsplitconic ofmultiplicityone from its period functional; fullcontainment,28functionals,degree '
  'andsheet normalization are checked. Actual transverse scheme intersections prove twoI2fibers. A sufficient exactdata inverse '
  'criterion succeeds on smoothsplitconic classes of this form; generalperiod kernels remain guarded.',
  'Construct general Chow/correspondence composition and familydescent beyond the fixed additivecatalog, explicit '
  'precision/height bounds for analytic-to-exact reconstruction and non-complete-intersection targets. Full192principalfunctions '
  'and original312fixedproductwitnesses are completedinputs. Find the remaining singularfiber/components and '
  'genericfiber/Jacobian/torsor equations, exact fiberparameter ofC116 and originalmarking comparisons. Preserve the existing '
  'index2 nosection result only for its namedfibrations.'),
 (83,
  'New integral work supplies the actual31-cellular-to-bar map and1984 group-ring Q8 face identities, while exact root '
  'normalized-bar cohomology retains H2=(C2)^4. The actual central lift95=-I2 fixesN and acts-M, so invariant Hom(Nab,M) iszero; '
  'the twisted transgression cannot detect nonsplitting. New higher signed strands and Catalan fillings retain coefficient and '
  'carrier guards.',
  'Original signedF3/F3d, full higher coherent/cup/deRham geometric comparison, coefficient-one transgression and totalH6 '
  'remain. Finite face identities do not annihilate groupH2 or supply inverse forgetting/175 recovery.'),
 (83,
  'The exact marked residual C0+C3-C116 now reconstructs a smooth split conic with full28 residue tests, containment, degree and '
  'sheet normalization. Its ordinary sextic-cover Jacobian formula and complete-intersection annihilator degrees justify an '
  'exact-input degree2/3 success criterion. Actual Eplus cut-basis integral gluing is a separate period producer.',
  'Certified approximate-period-to-exact conversion, original Pham/Betti/cochain map and genuine K3 Fisher metric remain. The '
  'conic criterion uses exact marked input and does not turn marking-cover H1 into surface periods.'),
 (88,
  'The actual residual conic plus exact scheme intersections give two I2 fibers: each pair has two transverse unramified points '
  'and no point at infinity. This distinguishes I2 from the previously possible III; the named index2 fibration still has no '
  'section under fullNS18.',
  'Compute lambda=f(C116), other singular fibers/components, generic-fiber/Jacobian/torsor equations and descent. Other '
  'primitive isotropic classes remain a separate search.'),
 (89,
  'All60 new determinant recipes retain the exact algebraic sheets/places and full multiplicity-one divisors; the original312 '
  'product witnesses retain fixed F1/F2 supports. The actual two-conic coefficient cover gives14 equations and a selected NS144 '
  'component, but does not choose scalar transition functions for all principal-function families.',
  'Relative section transition functions, function-level descent and general Chow composition over intermediate receivers '
  'remain. The explicit fixed product witnesses supersede only the old missing312 clause.'),
 (89,
  'The new residual conic is reconstructed in its actual degree64 field, and all60 function recipes retain individual '
  'fields/places. The two-conic model of the NS cover retains a literal initial pair rather than discarding its embedding. These '
  'constructions respect the existing complex continuation data.',
  'Ordered original complex-to-finite place maps, integral specialization and original134 marking remain unprovided; complex '
  'exact coefficients alone do not supply them.'),
 (89,
  'Two copies of the seven actual anti-conic coefficient equations B²-A³=P_a, with ordered catalogpair(0,12) as initialpoint, '
  'present the selecteddegree144 fullNS markingcover component. The exactJacobian is432Res(A,B)²; the resultant is nonzero on '
  'the smoothbase. The firstconic has orbit48/stabilizer3 and thepair has trivialstabilizer, so no extraauxiliary rcover is '
  'introduced. Its normalization overP1 gives the existing genus49 compactification. The14affineequations and selectedcomponent '
  'are concrete, while expandedprimeideal,normalizedboundarycharts andtauquotientfunctions remainuncomputed.',
  'Compute the selectedcomponent primeideal, explicit normalizedboundary/ramificationcharts and degree16 quotientfunctions to '
  'the degree9 genus1taucover; construct function-level descent and Chowtransition data. Compute actualtranscendentalrank4 local '
  'systems at0/infinity and originalrelative18/special84/integral134, orderedcomplex/finiteplaces, geometriccochains anddeRham '
  'comparisons. The explicitNScover is not the fullH2 period system.'),
 (88,
  'The principal-function domain is now the entire192 integral relation kernel, and its activation constructs every original312 '
  'fixed-product witness. Independently the marked-class-to-conic procedure has a proved exact-input smooth split-conic domain '
  'and explicit degree2/3 equations, with containment/fullclass checks beyond the annihilator kernel.',
  'Analytic precision/height bounds, broader non-complete-intersection/codimension2 reconstruction and family Chow composition '
  'remain. Full192 and original312 constructors are completed inputs, not the same inverse problem as arbitrary period '
  'reconstruction.'),
 (83,
  'The original noncommuting B81 heat is now positive for all real t>=1/10 by an exact continuous interval certificate. An exact '
  'characteristic-polynomial comparison forces every proposed same-clock BJ=JG intertwiner to have rank at most1. New Work2 '
  'phase and nonuniform metric optimization are actual finite carrier probes; they do not supply a geometric marking.',
  'Original geometric period/cochain map, faithful requested-state/physical-clock intertwiner and the specified metric/phase '
  'connection remain. DirectH1 nonisogeny guards are unchanged.'),
 (83,
  'The completed index36 mixed transfer and coupled fivefold polarization are inputs. New64 affine quotient charts normalize the '
  'graphK2 quotient and identify its own descended4Theta type(1,4,4). The new root twistedQ8 H2/inflation is a different '
  'integral receiver.',
  'Global projective gluing/dual and originalcoupled marking/period maps remain. No substitution of the quotient polarization or '
  'Q8 module for the original fivefold is permitted.'),
 (89,
  'The actualNS cover now has a selected two-conic coefficient presentation and explicit etale Jacobian432Res². Its finite/outer '
  'monodromy remains the completed inherited input, and the cover still has degree144/genus49.',
  'Actual transcendentalrank4 local systems at0/infinity and originalrelative18/special84/integral134 remain. Normalized '
  'boundary equations and tau quotient functions are the next cover operands.'),
 (83,
  'Normal affine charts and their explicit multiplication now replace the old raw invariant-field-only quotient boundary. The '
  'scalar4Theta descent is computed with its own polarization type. All three marked2-torsion pairs and the2Theta obstruction '
  'remain retained.',
  'Projective gluing, polarized dual, originalcoupled fivefold comparison and marked family descent remain; normal affine charts '
  'do not automatically supply those maps.'),
 (83,
  'Geometry now computes actual characteristic3 J7 Dieudonne data and an embedded3-primary kernel operand; root computes the NS '
  'coefficient cover. Neither changes the complex genus2 level3 Weil-pairing target, which has different receiver and place.',
  'Construct the actual complementary genus2 level3 torsion divisor with retained place and nonzero Weil pairing; do not replace '
  'it by characteristic3 BT1, order7 kernel or cubic parameter cover.'),
 (83,
  'Three retained integral T4 cup forms define a new centralT3 extension whose rank3 commutator kernel has Plucker form '
  '-a²-b²-c² and source Bogomolov quotientZ3. Every separate one-dimensional central quotient has zero such obstruction. This is '
  'a genuine coupled changed receiver, not the original abelian pi1(E²).',
  'Compare this coupled cup/central-extension receiver with actual original geometric cochains and retained metric; original '
  'abelian Bogomolov zero, field/integrality guards and broader comparison remain.')]
assert len(groups)==14 and len(passes)==15
response={}
for group,p in zip(groups,passes):
 for sid in group:assert sid not in response;response[sid]=p
extra={'t413-mixed-full36-kernel-quotient-equations':12,'t413-tau48-two-missing-principal-directions':1,'t413-original-a-local-inertia-to-global-marking':7,'t413-original-a0-infinity-simple-elliptic-monodromy':11,'t413-tau-residual-quartic-geometric-support':0,'t414-branch-tau-Fermat-cover-to-full-NS':7,'t414-smooth-tau-quartic-elliptic-H1':0,'t414-complete48-principal-to-full192':1,'t414-Fermat-parameter-cover-period-guard':7,'t414-CM15-polarized-Clifford-half-twist-comparison':0,'t415-Ciani-integral-Jacobian-new-receivers':0,'t415-NS18-discriminant-gluing-forced-complement':7,'t415-actual-bidomain-delayed-entropy-state-comparison':9,'t415-catalog90-principal-to-full174':1,'t415-chosen-square-E-compiler-H1-guard':9}
extra.update({'t416-NS144-marking-cover-not-period-cover': 7, 't416-Q8-original-geometric-coefficient-module': 2, 't416-actual-genus-one-index2-pencils': 4, 't416-pencil-residual-degree2-cycle': 4, 't416-principal132-effective-domain': 8, 't416-tau-resolvent-full-NS-cover': 7, 't416-integral-bogomolov-changed-receiver': 14, 't416-integral-heisenberg-changed-receiver': 2, 't416-integral-inverse-changed-receiver': 2, 't416-integral-octic-changed-receiver': 3, 't416-integral-q8-changed-receiver': 2, 't416-integral-signed-changed-receiver': 2, 't416-integral-work2-changed-receiver': 9})
response.update({k:passes[v]for k,v in extra.items()})
expected={x['discovery_id']for x in role['complete_current_discovery_consumers']};assert set(response)==expected,(expected-set(response),set(response)-expected)
rows=[]
for q in role['complete_current_discovery_consumers']:
 producer,probe,debt=response[q['discovery_id']];n=q['consumer_test_ordinal']
 rows.append(dict(discovery_id=q['discovery_id'],consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=route(n),changed_producer=route(producer),new_receiver_local_probe=probe,remaining_original_receiver_input=debt,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-probes-v1.json',dict(schema='Theory417MarkingDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
source_groups={'2609.17703v1-prym-polarization':0,'2609.33826-integral-transfer':10,'MS1908.03221v2':8,'bruin-flynn-testa-1401.0580-genus2-3torsion':13,'chen-lee-2609.37268v1-A-root-monodromy':7,'dlmf-23.6-elliptic-periods-1.2.8':3,'fonollosa-2609.33491-Kummer-valuation-marking':7,'huybrechts-K3-Picard-injectivity-Chow':1,'huybrechts-k3-nef-pencil-proposition3.10':4,'maxim-vanishing-2020-Thom-Sebastiani':11,'milne-JV-Jacobian-divisorial-correspondence':0,'milne-abelian-varieties':12,'milne-monic-modular-integrality':0,'milne-svi-Riemann-integral-Hodge':9,'numerical-Cartan-2609.29598v1-polarized-integral-lattice':10,'pham-explicit-cycles-2609.27301':3,'pichon-pharabod-2401.05131v2':11,'schuett-shioda-2010-elliptic-surfaces':4,'stacks-03PA-06NE-etale-conic-lifting':6,'t415-graph-bidomain-2609.18351v1':9,'vertical-line-bundle-sign-2609.38442v1':5,'villaflor-loyola-1812.03964v5-conic-periods':3}
source_groups.update({8:2,19:9,'2609.23871v1':14})
sp=role['complete_inputs']['source_consumer_probes']['path'];sources=[]
for i,s in enumerate(read(sp)['rows']):
 n=s['consumer_test_ordinal']
 if n not in records:continue
 producer,probe,debt=passes[source_groups[s['source_id']]]
 sources.append(dict(consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=route(n),changed_producer=route(producer),new_receiver_local_probe=probe,remaining_marked_source_receiver_input=debt,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('source-consumer-probes-v1.json',dict(schema='Theory417MarkingSourceConsumers-v1',rows=sources,automatic_promotions=0))
bp=role['literal_binding_obligations']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
facet={'t403-discussion-geometric-cochain-comparison':83,'t404-discussion-k3-eight-section-conic-realization':88,'t404-discussion-k3-original-marking-finite-matrix':89}
for i in role['literal_binding_obligations']['mandatory_literal_binding_indices']:
 b=bindings[i];n=facet[b['facet_id']]
 watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{i}'),consumer_test_ordinal=n,current_producer_records=[route(n)],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],full_original_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('consumer-handoff-v1.json',dict(schema='Theory417MarkingConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=dict(tests=3,source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len(expected),watched_producer_bindings=len(watch)),opening_role=pin(rp),automatic_promotions=0,original_questions_preserved=True,qualification='Receiver-local current comparisons share the declared mathematical families; repeated consumer propagation earns zero independent research credit. Full original predicates remain pending.'))
print('PASS root currentconsumercoverage',len(rows),len(sources),len(watch))
