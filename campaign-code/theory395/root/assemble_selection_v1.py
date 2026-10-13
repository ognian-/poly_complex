"""Root's explicit current mathematical decisions and additive qualifications.

No candidate is admitted by score, source proximity or reviewer agreement.
The root must invoke --root-adjudicated after reading the pinned proofs.
"""
from pathlib import Path
from hashlib import sha256
import json,copy,argparse
R=Path(__file__).resolve().parents[3];D='campaign-code/theory395/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,z):
 b=z.encode()if isinstance(z,str)else(json.dumps(z,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists():assert q.read_bytes()==b,p
 else:q.write_bytes(b)
def textguards(v):
 if isinstance(v,str):return[v]
 if isinstance(v,list):return [s for q in v for s in textguards(q)]
 if isinstance(v,dict):return [str(k)+': '+(w if isinstance(w,str)else json.dumps(w,ensure_ascii=False)) for k,w in v.items()]
 return [str(v)]
ap=argparse.ArgumentParser();ap.add_argument('--root-adjudicated',action='store_true');args=ap.parse_args();assert args.root_adjudicated
paths={'analytic':'analytic/per-test-results-v1.json','geometry':'geometry/per-test-results-v1.json','integral-history':'integral-history/proposed-records-v1.json','root':'root/per-test-results-v1.json'}
proofs={'analytic':'analytic/primary-proofs-v1.md','geometry':'geometry/geometry-derivations-v1.md','integral-history':'integral-history/derivations-v1.md','root':'root/root-derivations-v1.md','continuity-review':'continuity-review/watched-producer-comparisons-v5.md'}
reviews={'analytic':'review-analytic/advisory-review-v1.json','geometry':'review-geometry-root/advisory-packet-v1.json','root':'review-geometry-root/advisory-packet-v1.json','integral-history':'review-integral/advisory-packet-v1.json','continuity-review':'review-interleaving/advisory-packet-v1.json'}
aq={r['ordinal']:r for r in read(D+'review-analytic/per-test-reviews-v1.json')['records']}
iq={r['ordinal']:r for r in read(D+'review-integral/per-test-review-v1.json')['tests']}
qualrows=read(D+'review-analytic/qualifications-v1.json')['rows']
notes={
1:'Actual all243-sector primal/dual proof and81 secondary comparisons replace the one-sector1170 result; the obsolete multiplier-gap debt is resolved, arbitrary84-phase optimization remains.',
2:'A genuine map to the standard minimal CW three-skeleton T3 wedge S3 retains the named primitive class with H3 rank2; it does not supply original factorization uniqueness.',
3:'The primitive dual sphere-degree map uses cellular coaction, not an undeclared raw product map; the full original relative attaching word remains.',
4:'Actual graph-of-groups H2 and the free-kernel LHS sequence determine incoming images; finite group orders alone would not. Explicit bar3 representatives remain.',
5:'The actual signed multiplication is a LEFT module operation; rank47 equality and saturated rank40 relations are valid with that handedness.',
6:'The original density gives a static event-to-native full-state encoder; inherited macro executions are inputs and do not prove a timed observer.',
7:'The boundary inverse-CDF derivative obstruction applies to a closed-box C1 chart;95 is a graded marking, not a supplied list of one-forms.',
8:'Post-stop independence and retained residual disintegration are actual measurable laws; the finite initializer discards R and supplies no timed continuum primitive.',
9:'The certified unique strict local minimum uses the full declared three-amplitude angular family; no global entropy optimum or entangled transport is inferred.',
10:'Transported L2 Riesz partial isometry and Fisher defect are valid. Correct the form domain versus operator domain; no source reverse-Lp transfer.',
11:'The anchored lower entrance has the displayed resolvent and a negative-infinite past; the pre-anchor path is not an independent two-sided Brownian process.',
12:'The scalar strongly local H1 projection obstruction is receiver-specific; charged counting exponent3/2 does not exclude nonlocal or matrix-valued bridges.',
13:'The constructed positive two-scale mixture matches three residues and strip, then fails the fourth residue and regular moment; no universal Fox-H exclusion.',
14:'The infinite damped kernel is trace-class; the beta checker needs independent Gamma primitives with one common positive rate and retained denominator dependencies.',
15:'The actual integral Picard cube identity comes from the theorem of the cube, with mixed maps and field pinned; its matrix shadow alone is insufficient.',
16:'The ordered-pair integral chain homotopy repairs the actual signed power cup defect; mixed higher coherence remains open.',
17:'The nontrivial depth2 invariant character is real but is not the original honest splitting ratio or a proved K0 extension.',
18:'All306 harmonic isolated fibres and18 relabelings fail the target under the specified deck-equivariant guard; other isolated donors remain open.',
19:'The lambda-ring/Porteous producer class stays within V. This is not a statement about every K0 class or Hodge cycle.',
20:'The scalar normal-frame ambiguity is witnessed by lambda-squared determinant change; the missing original frame cannot be supplied by naming a normalization.',
21:'Normalization endpoint rational equivalence kills the fixed stabilized compactified-Jacobian push; universal stack and smoothing compatibility remain.',
22:'Actual integral Rees H1 consists of two regular C2 modules. Replacing its index4 eigenlattice by a split direct sum manufactures false torsion; weighted collision is a separate receiver.',
23:'The actual six-curve invariant lattice is primitive rank6 with discriminant81; the rank16 complement and original KS marking are not constructed.',
24:'The full graph/direct-sum class fails coefficient/tau/Ext simultaneously; arbitrary perfect kernels and extensions remain possible.',
25:'The enlarged actual lattice cosheaf has rank3 coefficient H0, not three components; the original complex toric/framing adapter remains absent.',
26:'The nonidentity integral product-to-c0 map is a written actual chain map into a contractible target; finite row experiments are a specialization shadow.',
27:'The rapid map is valid on the integral bounded product. Scalar3^-j commutation needs an additional common admissible localized source domain.',
28:'All3042 actual seam differences have triangle/corner-prism fillers with exact Stokes; global deck coherence remains distinct.',
29:'The primitive invariant K3 lattice is geometric, but does not identify its complement or full original eigenspace marking.',
30:'Zero entropy excludes every fixed-step measurable Bernoulli factor of the specified periodic shear; it is not a no-go for all forces or random clocks.',
31:'The actual Cartier ranks yield p-rank0 and a-number2; a complementary deRham basis and integral F,V/cup comparison remain.',
32:'Graph-image curves cannot generate the required transcendental coefficient, and diagonal Ext exceeds the cap; a non-graph kernel is a concrete next producer.',
33:'The20-parameter upper-right extension block has400 zero quadratic products; mixed Atiyah obstructions and three normal lifts remain missing.',
34:'The new Fisher and scalar-projection obstructions narrow the original E81 map request; an old sector bound does not remove them.',
35:'The varying NPT factor has a uniform additional initial production bound; full evolved/integrated nonfactorizing production is still pending.',
36:'The translated periodic strip supplies a scoped force solution with exact nonzero exit traction; pressurexy is not periodic and creates extra force.',
37:'All maps from the original T4 three-skeleton to this aspherical Heisenberg target kill H3 by the abelian pi1 image; a changed nonabelian source is separate.',
38:'The original marked commutator face has no lift under the prescribed Heisenberg generator labels; this detects information lost by abelianization.',
39:'The Heisenberg Massey class supplies an actual secondary detector despite zero ordinary triple cups; an original affine/MHS identification is not supplied.',
40:'The static h-bin native encoder and full inverse are valid; original clock and conditional routing are distinct obligations.',
41:'The unique compactified two-atom boundary minimizer has one atom tending to infinity; it is not an infinitely supported finite-valued probability law.',
42:'Actual64-torsion and deck matrices extend the finite tower; raw and normalized bases differ, and a full Tate/original period map remains.',
43:'The prime5 H1 half-swap and connecting class survive, but the prescribed NS denominator10 forbids its integral retained NS action.',
44:'The changed computable-real register signature executes the stated operations. It is not a compilation into the unchanged original primitive language.',
45:'The entire declared faithful stationary-population NPT family has the lower ratio bound; arbitrary population/ancilla families remain open.',
46:'The tensor-four integral cup homotopy repairs the earlier strict-cup failure without changing lattice normalization; original95 geometry and higher mixed coherence remain.',
47:'The actual F2 norm class improves index8 to2 and Tate cohomology proves optimality within that class; cycles outside it are not excluded.',
48:'The complete W3 coefficient presentation and ordinary Kahler module expose necessary extra Witt relations; universal Witt initiality is not claimed.',
49:'Whole stopped joint laws preserve shared Gamma numerator dependencies. Source residual independence does not supply a native continuum observer.',
50:'The order11 translation difference is an actual integral CH1 class invisible to all25 functionals; exact order uses pushed principal divisors and theta detector.',
51:'A prime5 component preserves the connectingZ5 and H1 half-swap while characteristic3/rationalization loses it; NS and H1 actions remain different.',
52:'Original95 means1+4+6+84 graded homology. Completed torus projection kills80 top classes; any adapter extending across its4cells has rank at most4.',
53:'The graph-identity comparison of word-power attachments can kill integral loop and mod2 cup data; full-state observation alone is insufficient.',
54:'All27 strata have exact constraints, but capped central Boolean counts are not a complete stabilizer distribution; expensive enumeration was not independently reconstructed.',
55:'The actual324-vector winner and85 periods continue globally through the new phase law; this does not create the still-missing original graded95 geometric map.',
56:'Distinct HPL retractions cannot share one positive ambient orthogonalizing metric; identity abstract transport is a chain map only at equal alpha*beta.',
57:'The new exact order11 cycle lies outside the old2/67 sector; same-prime relations and the universal kernel remain open.',
58:'All seam Stokes and corner boundaries are checked; antisymmetrized rational forms differ from integral bar cocycles by a retained half-product correction.',
59:'The full Heisenberg spectrum and scalar Sobolev projection obstruction narrow particular adapters, preserving nonlocal/matrix-valued possibilities.',
60:'The actual all85-preserving binary chain map cannot be a positive all-prism isometry. Its semidefinite relaxation is not a positive ambient metric.',
61:'The exact Schur optimizer is on the PSD boundary; state the half-objective convention for the reported multipliers and retain the independent Markov obstruction.',
62:'The scalar geometric projection obstruction and Fisher defect do not obstruct the actual PF martingale generator; no original geometric derivative is supplied.',
63:'The conilpotent bar induction gives all finite arities with signed tensor homotopy; finite checks instantiate the proof and do not prove analytic completion or Floer realization.',
64:'New near-pole trace calls and exact residues stay inside the existing checked-service budget; no native constructor or new law is inferred.',
65:'Whole post-stop tail independence includes the stopped word/time, while pre-stop dependence and physical access remain explicit.',
66:'The actual odd Chow extension retains NS14 and nonzero H1. The stronger NS25 obstruction rules out every nonzero H1 block with the same full cup guards; change the target or guard.',
67:'Admit finite M6 ordered-source mathematics. The unsupported global A3 tensor tower is excluded; record74 separately constructs the actual interleaved AF realization.',
68:'The actual order13 CH1 target on J13 times J11 preserves43 functionals; no original CM15 H1 or characteristic-zero bridge follows.',
69:'The full F3 six-cycle2-torsion module excludes an odd-degree elliptic retract killingdelta7, not all F3 cycle mechanisms.',
70:'The exact P-tail continuation and superlinear survival buffers support the mass-metric domain/resolvent limit; no canonical source zeta measure follows.',
71:'The actual nontracial PF martingale has36-fold detail growth and a large modular centralizer. Only the general modular-localization source lemma applies.',
72:'Fixing every literal85 mark under all prisms forces identity, ruling out nontrivial removal with those exact guards; homology-only projection changes the receiver.',
73:'Integral transfer on the actual square and declared winding powers preserves the full word, with a Bockstein-confirmed cup square; G4/G5 and physical interfaces remain.',
74:'Actual labelled paths repair the finite-center gap through an interleaved B tower. Coefficient4 gives a monotone CP generator and two nested comparisons give fractional domains without assuming commutation. The actual chosen order also gives strong commutation and sharp constants; a changed order has an exact nonzero commutator.'}
assert set(notes)==set(range(1,75))
primary={};assign={};refs={}
for lane,p in paths.items():
 ass=read(H+'assignment-'+('root-cantor'if lane=='root'else lane)+'-v1.json')
 for t in ass['tests']:assign[t['ordinal']]=t
 for i,c in enumerate(read(D+p)['records']):
  n=c['ordinal'];assert n not in primary;primary[n]=(lane,c);refs[n]=dict(manifest=pin(D+p),json_pointer='/records/'+str(i),full_record_preserved=True)
assert set(primary)==set(range(1,74))
newpath=D+'continuity-review/new-scoped-record-proposal-v1.json';new=read(newpath)['records'][0];primary[74]=('continuity-review',new);refs[74]=dict(manifest=pin(newpath),json_pointer='/records/0',full_record_preserved=True)
# Requiring this pinned fresh review prevents publication of the former tensor claim.
for p in reviews.values():pin(D+p)
adjudication='# Theory395 root mathematical adjudication\n\nRoot has read the current receiver derivations, exact/interval evidence and independent reconstructions. These decisions admit scoped written results only; the two separately callable checker admissions are explicit contracts. Automatic promotions remain zero. All63 broad parents, the complete historical contexts and15 benchmark hard gates remain open.\n\n'
adjudication+='The original95 is a graded1+4+6+84 marking. The AF tower is not A3 tensor M6 indefinitely. Original CM15 H1/cup maps, physical timing, all-source hypotheses and integral retained choices remain actual producer obligations. Failed constructions and preliminary evidence are preserved additively.\n\n'
adjudication+='\n'.join(f'{n}. {notes[n]}'for n in range(1,75))+'\n\n'
adjudication+='The six analytic review qualifications, integral handedness and actual receiver corrections, geometry arithmetic trace qualification, stronger NS25 obstruction and latest interleaving review are controlling. The Schur multipliers12/5,18/5 use one-half the squared Frobenius objective; for the unhalved reported cost12/5 they double. Source s=2 conditional/telescoped Farsi uses w=mu squared and an explicitly chosen2-by3 order, not a canonical forced-vertex Dixmier/PB operator. Selective Lean verifies only retained_odd_complement (propext); no global geometric/analytic formal proof is inferred.\n'
freeze(H+'mathematical-adjudication-v1.md',adjudication)
rows=[];decisions=[]
for n in range(1,75):
 lane,c=primary[n];t=assign.get(n);receiver=c.get('actual_changed_receiver',c.get('actual_receiver'));statement=c['statement'];remaining=c['remaining_operand'];nxt=c['next_exact_test'];guards=textguards(c.get('guards',[]))+[notes[n]]
 evidence=list(c.get('evidence',[]));review=D+reviews[lane];depth='Written proof and exact receiver-specific reconstruction at the depth explicitly stated in the pinned review; no full binding audit inferred.'
 if lane=='analytic':
  v=aq[n];guards.append(v['review']);depth=v['review']
  for q in qualrows:
   if n in q['tests']:guards.append(q['correction'])
 if lane=='integral-history':
  v=iq[n];receiver=v['current_receiver_replacement']or receiver;guards.append(v['review']);depth=v['review']
 if n==27:
  statement='The corrected horizontal Roos chain map extends continuously from integral bounded product arrays to the rapid scalar graph domain using weight3^(h+j²). Scalar3^-j commutes on a common admissible localized/controlled-growth source domain only; it does not preserve the integral source product. A j-shift has explicit weight defect3^(2j+1).'
  remaining+=' Supply the common localized source domain before an actual vertical-chain commutation claim.'
 if n==5:guards.append('Integral LEFT coefficient module. The sealed primary right-module label is withdrawn; no opposite-ring conversion is silently made.')
 if n in [2,3]:guards.append('The three-skeleton uses the standard one-vertex minimal CW target T3 wedge S3. Cellular approximation/coaction gives the written continuous map; a raw product map is not automatically cellular.')
 if n in [23,29]:guards.append('Source intermediate label is Theorem2.2; actual primitive-lattice invocation is Theorem1.4 and Corollary2.7. Rank16 complement remains unmarked.')
 if n in [50,57,68]:guards.append('The F9/F3 trace vanishes already overF3: restriction gives zero and restriction/corestriction gives2-torsion, while the cycle has odd prime order.')
 if n==52:guards.append('Canonical completed-torus H3 projection has rank4; an arbitrary extending adapter has rank at most4, not necessarily exactly4.')
 if n==61:
  statement=statement.replace('with exact multipliers12/5 and18/5 and zero PSD dual','with exact multipliers12/5 and18/5 for the half-squared objective (double for the unhalved cost) and zero PSD dual')
  guards.append('Reported squared distance is12/5; the submitted multiplier normalization uses half that objective.')
 if n==67:
  receiver='Exact finite M6 ordered binary/ternary PF-uniform tail and abstract conditional tensor continuation. Actual35-endpoint global realization is separately constructed by the explicit path-labelled interleaved B tower in current record74; it is not A3 tensor M6^n.'
  statement='On the actual six-copy conditional block, L=4(E_M2-E_scalar)+8(I-E_M2) has matrix multiplicities1,3,32 and the source diagonal restriction. The ordered abstract continuation has two eigenvalue families growing6 with multiplicity36 and heat abscissa2. Its actual embedding requires record74\'s interleaved tower and finite coefficient4 correction; the original unsupported A3 tensor-tower identification is not admitted.'
  guards.append('The review hold on the global tensor identification is retained; the explicit actual interleaving is a separately proved construction, record74.')
 if n in [71,74]:guards.append('The source ordered operator uses the s=2 conditional/telescoped cylinder law with w=mu² and explicitly chosen2-by3 labels. Canonical Dixmier/PB measure and forced-vertex source operator are not identified.')
 if n==71:
  evidence.append(pin(H+'experiments/relative-gauge-scale-v1.json'))
  statement+=' Relative-gauge pinching commutes with the actual expectations and generator on its domain; its base fixed-space rank24732 differs from modular rank20844.'
 if n==74:
  statement+=' For the actual endpoint-j then copy-q ordering, endpoint pinching commutes with the binary M2 expectation on every phase component. Hence the two generators strongly commute, and1/9 and23/15 are sharp comparison constants. Exchanging copy1 and3 in a d=3 component gives [E_endpoint,E_binary](E_03)=-(E_14+E_25)/3, so commutation depends on the retained ordering.'
  guards=[g for g in guards if not g.startswith('Source and original coarse operators need not commute')]
  guards.append('Actual retained-order strong commutation is proved. Changed orders can fail it; the alternate domain proof through two nested comparisons remains valid without commutation. The upper sharp constant is a supremum, not attained at a finite level.')
  remaining='A strict actual labelled expectation/embedding checker and a classification of changed copy orders remain; the retained-order commutator and sharp constants are completed inputs. Original physical/geometric state/core maps and full four-colour/875-start graph/Cstar obligations remain.'
  nxt='Serialize a strict order-sensitive labelled intermediate PF tower and coefficient4 checker; classify changed-copy-order commutators against the explicit noncommuting control, then compare an actual original geometric or recorder representation and its form/domain guards.'
  evidence.extend([pin(D+'review-interleaving/retained-order-discovery-v1.md'),pin(D+'review-interleaving/ordering-commutator-v1.json')])
 if n in [60,61,67,71,74]:evidence.append(pin(D+'review-interleaving/advisory-packet-v1.json'))
 if n==66:evidence.extend([pin(H+'OddComplement.lean'),pin(H+'odd-complement-lean-v1.txt'),pin(H+'review-qualifications-v1.md')])
 if n in [14,73]:evidence.append(pin(D+'review-runtime/'+('beta'if n==14 else'square')+'-service-audit-v1.json'))
 evidence += [pin(D+proofs[lane]),pin(review),pin(H+'mathematical-adjudication-v1.md')]
 unique=[]
 for e in evidence:
  p=pin(e['path']if isinstance(e,dict)else e)
  if p not in unique:unique.append(p)
 parents=c.get('parents')or(t['missing_registered_producer']['registered_commitment_ids']if t else[])
 tr=dict(manifest=pin('campaign-code/theory394/root/successor-test-portfolio-v1.json'),json_pointer='/tests/'+str(n-1),full_record_preserved=True)if t else None
 consumed=c.get('consumes_record_ids',t.get('consumes_record_ids',[])if t else[])
 # Primary analytic records keep this information in their full original test.
 if t:consumed=list(dict.fromkeys(consumed+t['consumes_record_ids']))
 r=dict(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory395',id=c['id'],ordinal=n,title=c.get('title',c['id'].removeprefix('t395-').replace('-',' ')),lane=lane,integration_lane=lane,actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=list(dict.fromkeys(guards+[remaining])),candidate_guards_preserved=c.get('guards',[]),consumes_record_ids=consumed,parents=parents,test_ordinals=c.get('test_ordinals',[n]),source_action_ordinals=t['source_action_ordinals']if t else c.get('source_action_ordinals',[]),full_original_record_refs=[refs[n]],original_candidate=refs[n],full_inherited_test_ref=tr,current_receiver_ref=t.get('current_scoped_input_ref')if t else None,inherited_receiver_description=t.get('actual_receiver')if t else None,inherited_receiver_reference=tr,historical_inherited_hostile_controls=t.get('inherited_hostile_controls')if t else[],historical_controls_not_reasserted_as_current=True,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict=notes[n],independent_review_depth=depth,semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,callable_services={14:['t395-beta-ratio-exact-checker'],73:['t395-concurrent-square-integral-transfer']}.get(n,[]),no_global_formal_proof_inferred=True,written_proof=pin(D+proofs[lane]),evidence=unique)
 rows.append(r);decisions.append(dict(ordinal=n,decision='admit-scoped-with-guards',root_reason=notes[n],independent_review=pin(review),actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=r['guards']))
assert len({r['id']for r in rows})==74
for r in rows:assert r['actual_receiver'] and r['parents'] and r['remaining_operand']
freeze(H+'selected-clause-decisions-v1.json',dict(schema='Theory395RootClauseDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=decisions,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md')))
freeze(H+'selected-records-input-v1.json',dict(schema='Theory395RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,fresh_reviews=[pin(D+p)for p in sorted(set(reviews.values()))],root_decisions=pin(H+'selected-clause-decisions-v1.json')))
print('Admitted74 scoped receiver records with additive domain, lattice, current-receiver and actual-AF corrections; no parent/native promotion.')
