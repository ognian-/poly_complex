"""Root's explicit mathematical selection; no candidate promotes itself."""
import copy,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory399';H=D/'root'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,obj):
 p=H/name;assert not p.exists();p.write_text(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return pin(p)
def relative(x):
 if isinstance(x,dict):return {k:(str(Path(v).relative_to(R))if k=='path'and isinstance(v,str)and v.startswith(str(R)+'/')else relative(v))for k,v in x.items()}
 if isinstance(x,list):return[relative(v)for v in x]
 return x
old=read(R/'campaign-code/theory398/root/selected-records-input-v2.json')['records'];oldby={r['ordinal']:r for r in old}
assignment=read(H/'assignment-root-cantor-v1.json');tests={r['ordinal']:r for r in assignment['tests']}
mathpin=pin(H/'mathematical-adjudication-v1.md')
reviews={
 'geometry':pin(D/'geometry-review/advisory-review-v1.json'),
 'analytic':pin(D/'analytic-review/review-packet-v1.json'),
 'integral-history':pin(D/'surprise-integral-review/advisory-packet-v1.json'),
 'root-cantor':pin(D/'surprise-integral-review/advisory-packet-v1.json')}
CURRENT={
56:('The declared six-label Work2 compression has two positive wrap couplings beyond the original seven-edge native grid and second-order memory rank5. The exact cable comparison retains all85 linear marks and full84-constraint energy with shifted graph periods; it does not identify the native metric or clock.',
 'Actual81-vertex Work2 graph, declared six-label partition and original seven-edge two-by-one native graph, with their distinct metrics and states.',
 'A genuine original Work2-to-native metric/state and physical-clock map; deleting wrap couplings changes the current energy.',
 'Construct a retained-memory or path-valued original native transport that accounts for wrap couplings and all84 marked constraints; test force/clock and arithmetic action together.',
 ['root/native-graph-and-torsion-v1.json','root/cable-metric-output-v1.json','root/memory-and-cable-derivations-v1.md']),
60:('Actual175 linking spheres admit a local integral AW diagonal correction K and its next associator filler L. The mixed22-term diagonal and38-term associator defects are retained; all16 tether/sign characters have explicit power variance.',
 'Actual small ordered singular spheres at the175 new punctures, with retained tethers; original global fine Serre and168/166 attachment complex remains separate.',
 'A glued global original chain/cochain comparison with all fine diagonal, attaching maps and coefficient transports.',
 'Glue the explicit local K,L across the original characteristic maps and tethers, test their next coherence and old fine diagonal rather than replacing it by a declared augmentation DGA.',
 ['integral-history/geometric-sphere-aw-v1.json','integral-history/derivations-v1.md','geometry/geometry-derivations-v1.md']),
61:('A324-edge cable graph with lengths1/R_j realizes the exact original marked quadratic energy on all84 constraints. Four corrected rational cycle periods require a flux-dependent shift, and240 unseen circulations cost positive energy. Length-measure heat has a different low-frequency mass matrix.',
 'Explicit one-dimensional cable graph built from the actual324 dual incidence rows, all85 original linear observables and R weights.',
 'A controlled actual punctured-surface or other geometric/native realization preserving original tensor, cup, metric and physical time.',
 'Construct a controlled thickening or an explicitly changed nonlocal geometric domain; compare all84 marks, the flux-shifted graph periods, heat mass and original closed core.',
 ['root/cable-metric-output-v1.json','root/memory-and-cable-derivations-v1.md','analytic/primary-proofs-v1.md']),
63:('The actual source density is transported by explicit polynomial CDFs and recovers20/81 only after pulling the event back; the boundary is an irreducible quintic. The genuine D3 core scales horizontal and central clocks by9 and81, excluding a single shared clock in that mixed charged class.',
 'Original N3 density and initialized event with a declared CDF branch, actual D3 Heisenberg cover and retained native instruction law.',
 'Original native/physical reset, force and clock primitives and an actual common carrier for the DGA/bar and source law.',
 'Compile the algebraic inverse branch and stopped integer operations with a supplied original force/clock observation; retain anisotropic9/81 scaling and source initialization.',
 ['integral-history/derivations-v1.md','analytic/primary-proofs-v1.md']),
66:('The actual single J11(F9) has order58960 and five-primary order5. Its known anti-Frobenius class spans one direction, so three independent adjoint directions on J11^3 cannot inject into this original rational-point/Albanese receiver. The adjoint coinvariant calculation excludes an equivariant map to a one-dimensional representation.',
 'Actual J11 overF3/F9, its order-five class and changed triple-product adjoint module; finite rational-point/Albanese comparison only.',
 'Original rank10 coefficient/state map, original cup and enough actual target Chow directions; arbitrary Chow kernels and other fields remain unexcluded.',
 'Construct a larger eligible original cycle/Albanese receiver or non-Albanese Chow mechanism; test the full original state and cup while preserving the one-dimensional F9 five-torsion obstruction.',
 ['root/native-graph-and-torsion-v1.json','geometry/geometry-derivations-v1.md','integral-history/unaugmented-fox-and-associator-v1.json']),
71:('Actual congruence-block heat has cluster set[0,4C/e²] for t²H(t), C=94275900/529, with rigorous all-tail heat and Re(s)>2 zeta bounds. The normalized boundary-state extension keeps the modular fibre core but gives infinite product Hilbert heat multiplicity.',
 'Actual PF AF fibre congruence blocks, plus separately declared whole-block grouping/scaling and boundary tensor extension.',
 'Original geometric/native common core, fine-versus-block domain, physical clock and valid zeta continuation; normalized state is not Hilbert trace.',
 'Use the certified tail evaluator to test eligible geometric/native core maps and analytic continuation of the actual separated spectrum; construct a finite-heat boundary operator only with its state/action/domain guards.',
 ['af-source/constructions-and-bounds-v1.md','af-source/block-spectrum-probe-v1.json','af-source/independent-review-v1.md']),
72:('The actual Work2 average/detail decomposition admits a nonorthogonal idempotent chain lift, while an R-orthogonal lift would force [E,L]=0. For the reduced Palm DPP kernel, proper distinct-block conditioning violates the constant-kernel test. The full conditional kernel adds deterministic selected sites and must be checked separately.',
 'Actual81-vertex Work2 partition projection and324-edge incidence; reduced Palm versus full conditional DPP conventions explicitly distinguished.',
 'Useful original marked, integral, metric and cup-compatible updates beyond the bounded projection ansatz.',
 'Construct signed or changed-domain conditional updates with explicit cup corrections; compare both Palm and full conditional kernels and preserve all85 original marks or quantify exactly which change.',
 ['root/conditional-partition-dpp-v1.json','root/minimal-memory-output-v1.json','root/memory-and-cable-derivations-v1.md']),
73:('Literal31 unaugmented Fox rows now have exact inner-conjugation chain identities. The actual120-element section has14400 N-valued defects and a coherent nonabelian associator, giving a nerve action. The next equivariant projective presentation15→Omega7 has kernel8.',
 'Original concrete principal5 kernel with22 generators and31 relations, actualSL2 section, and separate finite-field projective resolution.',
 'All120 outer generator words, relation-disk fillers, unaugmented Smith/cup transport and original based recorder/building maps.',
 'Construct the missing outer22-generator words and relation-disk coherence and compare their nerve/AW action to the actual cellular Smith and cup data; continue the original projective resolution and other3-primary directions.',
 ['integral-history/unaugmented-fox-and-associator-v1.json','integral-history/next-syzygy-projective-presentation-v1.json','integral-history/derivations-v1.md']),
74:('The explicit boundary tensor actualPF algebra is unital AF with amenable action and faithful normalized quasi-invariant state. Its four-generator average is stationary UCP, not selfadjoint, and never erases all old cylinder information in finite time. No equivariant unital positive PF retraction exists.',
 'C(partial F2) tensor the actual nine-component PF AF algebra, declared boundary Markov measure and diagonal action.',
 'Simple source-action comparison, finite boundary heat and original native coins/common core; stationarity is not group invariance.',
 'Construct the source H-minimal simple-AF adapter or an eligible finite-heat boundary generator, and compare actual centered noise/native coins and full graph/modular maps without discarding the RN density.',
 ['af-source/constructions-and-bounds-v1.md','af-source/boundary-probe-v1.json','af-source/independent-review-v1.md']),
75:('Exact reachable/Hankel construction gives minimal finite linear memory dimensions2,2,3 for changed actual multi-pair/triple Work2 partitions, with initial detail, positive Gram and lattice indices4,3,8 retained. Orthogonal chain transport fails when averaging does not commute with L; zero-memory exact lumpings can still lose microscopic history.',
 'Literal finite scalar81-puncture Work2 Laplacian and its explicit rational orthogonal partitions, not the original RDIC generator.',
 'A composable original integral chain/cup, history/state and Gamma geometric receiver map; minimal finite linear memory is not full stochastic history.',
 'Compose exact memory realizations across nested original partitions, retain initial/detail and integral lattice data, and build the actual original chain/cup/clock map before identifying the Gamma radial or geometric compiler.',
 ['root/minimal-memory-output-v1.json','root/memory-and-cable-derivations-v1.md','surprise-integral-review/advisory-packet-v1.json'])}
rootrows=[]
for n,(statement,receiver,remaining,nxt,files)in CURRENT.items():
 rid=oldby[n]['id'].replace('t398-','t399-',1)
 rootrows.append(dict(ordinal=n,id=rid,statement=statement,actual_receiver=receiver,
  remaining_operand=remaining,next_exact_test=nxt,evidence=[pin(D/f)for f in files],
  guards=[remaining,'Native composition and full original predicate are not inferred.'],
  full_current_test=tests[n],automatic_promotions=0,whole_parent_closed=False))
rootpin=write('cantor-candidate-results-v1.json',dict(schema='Theory399RootCantorResults-v1',records=rootrows,all_ten_current_tests=True,automatic_promotions=0))
records=[]
for lane,file in [('integral-history','proposed-records-v1.json'),('analytic','per-test-results-v1.json'),('geometry','per-test-results-v1.json'),('root-cantor','cantor-candidate-results-v1.json')]:
 p=(H if lane=='root-cantor'else D/lane)/file;j=read(p)
 for i,r in enumerate(j['records']):
  n=r['ordinal'];prior=oldby[n];guards=r.get('guards',r.get('inherited_guards',[]));guards=[guards]if isinstance(guards,str)else list(guards)
  receiver=r.get('actual_receiver',r.get('actual_changed_receiver'));assert receiver
  if lane=='analytic'and n in [13,14,41]:
   receiver='Literal time-five Thorin target and six positive BetaPrime scales, fixed last inverse scale30, seven residues and regular Mellin values at1/2,1,2; public rational fibres retain their own moment targets.'
   guards+=['Eighth target42583788527452160/569742484311 is excluded on this certified branch; no whole-law identity.']
  if n in [9,45]:guards+=['Fixed-real phase uses Cb/lambda and corrected numerator change without M; saddle only at the actual amplitude critical point.']
  if n in [10,34,62]:guards+=['Unbounded adjoint is a supplied-core pairing identity; no equality of maximal domains inferred.']
  if n in [15,22,43]:guards+=['Underlying integral group splitting is not an integral MHS splitting; torsion extension remains nonzero before inverting its primes.']
  if n in [23,24,32,33]:guards+=['Multiplier12 is a polarization similitude; cohomological projector is not Chow idempotence. Primitive rows are only in the selected curve lattice; donor variation refers to the constructed family.']
  if n in [50,57,69]:guards+=['Rational Frobenius-fixed curve dual has dimension5 or8; geometric numerical divisor detectors have dimension25 or40. No full integral Chow identification.']
  statement=r['statement'];remaining=r['remaining_operand'];nxt=r['next_exact_test'];evidence=relative(r['evidence'])
  if n==70:
   statement+=' Root adopts the independent variational proof of O(e_n) norm-resolvent convergence for any divergent burn-in and terminal buffers on the same exact P-tail and uniform close-kernel receiver.'
   remaining='Original/native clock and geometric operator identification; stronger multiplier/form-domain transport, different continuations and nondivergent-buffer defects remain separate.'
   nxt='Construct the original geometric/native comparison and test the weakest actual endpoint-density conditions; retain multiplier-energy and transported-domain obligations separately from the now-proved divergent-buffer norm-resolvent limit.'
   evidence.append(pin(D/'analytic-review/norm_resolvent_reopening_v1.md'))
  origref=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
  record=dict(schema='Theory399RootSelectedScopedRecord-v1',id=r['id'],ordinal=n,title=r.get('title',r['id'].split('-',1)[-1].replace('-',' ')),
   campaign='Theory399',lane=lane,integration_lane=lane,record_kind='scoped-result',
   statement=statement,actual_receiver=receiver,remaining_operand=remaining,next_exact_test=nxt,
   guards=guards+[remaining],parents=prior['parents'],source_action_ordinals=prior.get('source_action_ordinals',[]),
   test_ordinals=[n],consumes_record_ids=[prior['id']],full_original_record_refs=[origref],
   original_candidate=origref,inherited_receiver_description=prior['actual_receiver'],
   current_receiver_ref=dict(manifest=pin(R/'campaign-code/theory398/root/selected-records-input-v2.json'),json_pointer=f'/records/{n-1}',full_record_preserved=True),
   evidence=evidence+[reviews[lane],mathpin],written_proof=mathpin,current_guard_adjudication=mathpin,
   authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict='admitted-with-explicit-receiver-qualifications',
   root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,
   independent_review_depth='Current family-specific mathematical review and exact changed controls; no claim that every consumer was an independent experiment.',
   automatic_promotions=0,full_parent_closed=False,original_completion_tests_pending=True,
   native_composable=False,native_input_inferred=False,native_ports=[],semantic_executable=False,
   callable_services=[],callable_service_admission='Separate runtime review and root registry admission pending',
   no_global_formal_proof_inferred=True,status='ADMITTED-SCOPED-WITH-GUARDS')
  records.append(record)
assert len(records)==75 and sorted(r['ordinal']for r in records)==list(range(1,76))
records.sort(key=lambda r:r['ordinal'])
out=write('selected-records-input-v1.json',dict(schema='Theory399RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,root_decisions=mathpin,fresh_reviews=list(reviews.values())[:3],records=records))
print(json.dumps(out));print('Root selected75scopedresults; native0; wholeoriginalclosures0')
