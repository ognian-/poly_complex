"""Root-authored receiver-local decisions; invoke only after reading the reviews."""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory396/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,z):
 b=z.encode()if isinstance(z,str)else(json.dumps(z,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists():assert q.read_bytes()==b,p
 else:q.write_bytes(b)
def strings(v):
 if isinstance(v,str):return[v]
 if isinstance(v,list):return [s for x in v for s in strings(x)]
 if isinstance(v,dict):return [str(k)+': '+(x if isinstance(x,str)else json.dumps(x,ensure_ascii=False))for k,x in v.items()]
 return []
# These are mathematical decisions, not scores generated from candidate titles.
NOTES='''1|Work2 genuine multiplier wall and released coordinate|The inward separating direction proves the exact wall is maximal over all multipliers; endpoint feasibility and 80 secondary/162 primary gaps give global validity on the stated interval. The all-phase bound35/3 is a feasible section, not an optimum.
2|Original fundamental groupoid on the punctured abelian surface|The inclusion fixes all81 objects and winding labels. Correct the false power-three loop-only witness: factor through target object e0, which has no source object preimage. The old winding-e0 factor through target0 does have a lift.
3|Integral puncture cycles and relative boundary map|The actual original cube boundaries yield80 residue cycles and four torus cycles, with the exact integral84 pairing. The radial formula is continuous piecewise rational, not piecewise affine.
4|Explicit bar transgression and incoming group differential|The normalized C5 bar3 cycle and saturated integral Fox coordinates give4mod10 and6mod10 under the stated bases; inclusion9 is consistent. The global two-primary incoming source remains missing.
5|Integral left syzygy section and chosen cellular realization|The actual left coefficient chain splits integrally and admits a chosen simply connected CW realization. Its original coefficient-ring action is not supplied by cell slides.
6|Native recorder words and a retained biased bit|The full432 three-word family and324 selector states execute and invert. Each selector has unconditional mass1/324 and conditional mass1/9 in its graph-pair fibre; the bit has conditional mass4/9.
7|Object per dimension and actual geometric period coordinates|The original graded1,4,6,84 marking now has an actual punctured carrier and all85 Work2 columns factor through84 periods. This is mixed-weight open geometry, not a compact pure-Hodge receiver.
8|Exact native Bernoulli bit and denominator obstruction|One independent4/9 bit is an actual finite native producer. Two independent such bits cannot arise from the same nine equiprobable atoms, since16/81 is not k/9.
9|Angular entropy directions and coupled quantum descent|The imaginary second derivative is certified at the rational center, not the entire old stationary cube. Moving diagonal reference and fixed-expectation coupled NPT descent are distinct calculations.
10|Parallel vector connection and positivity guard|The skew connection restores the scalar Laplacian and constant line. A rotating componentwise order fails positivity; a separately changed matrix algebra can be CP.
11|Physical clock variation and native observation|A C1 observable under a regular absolutely continuous clock has zero quadratic variation. This excludes that specified realization of the anchored Brownian log process, not irregular clocks.
12|Finite matrix geometric extension and puncture curvature|The changed M81-valued module realizes the finite tail and exact state/generator square. It does not embed an infinite AF tower in M81 or identify the original scalar receiver.
13|Fox H Mellin matching on certified positive mixture branches|All800 saved positive three-scale boxes match four residues and p1; their fifth residues fail. Other positive mixture branches were not exhaustively excluded.
14|Decreasing damping and sharp trace threshold|The law-specific trace threshold p>1+3a/2 is sharp for the stated power family. The stronger pointwise threshold p>1+2a is sufficient, not asserted necessary.
15|Actual common-open cube maps on the punctured carrier|The theorem of the cube restricts to eight actual maps on a common dense open W in A cubed. It does not give eight total maps from U cubed to U.
16|Signed mixed third cup homotopies|The2430 Hom identities and16 nonzero third components supply the declared tensor-four comparison. The fine quotient fails cup descent; postcomposition on coarse inputs is a different valid operation.
17|CM15 depth character extension and invariant-lift obstruction|The character extends to K1 but all lifts invariant under the34 actual K0 matrices fail the rank31/32 system. It is not the original honest splitting ratio or an H1 surface map.
18|Equianharmonic CM donor and induced-type failure|The CM57 type is not induced from CM19; the specified order-three symmetry donor cannot contain the required simple dimension-nine factor. Other isolated donors remain open.
19|Cubic Fano cylinder producer remains in the old span|The actual Plucker curve cylinder has class36h squared and degree108 in V. This is a producer-class result, not exclusion of all cubic cycles.
20|Normal-frame determinant from two metrics|The oriented determinant formula requires the actual two Gram matrices. A determinant-three model verifies the recipe, not the missing original Blaschke data.
21|Universal nodal conductor and Poincare contribution|The global Poincare term prevents replacement by fibrewise torsion cancellation. Full stack, rational-tail and two-normal-line compatibility remain pending.
22|Integral Rees cochains and guarded open algebraic carrier|The full equivariant cellular complex and normalized node stalks are supplied. Full constructible nearby-sheaf attachments remain absent. The open carrier obstruction concerns smooth projective divisorial compactifications only.
23|Integral K3 coinvariant Betti lattice from Pham cycles|Proper compact-pair transport and integral pair duality identify the full rank16 compact coinvariant lattice. Its signature(2,14) prevents treating the whole lattice as algebraic cycles; KS normalization remains missing.
24|Non-graph perfect kernel below the Ext cap|The ideal graph kernel has Ext2 upper bound132865 below523779, but tau is zero. Its spherical-twist orbit retains that obstruction; arbitrary kernels remain possible.
25|Valued lattice framing and retained index|The diagonal2,1,1 framing transports intersection matrices with ambient index2. It is not unimodular and does not itself supply the original complex building map.
26|Localized Roos map and nullhomotopy|Common-denominator localization supports the actual chain map and nullhomotopy K=H_CW. Individually localized product coordinates are a different unsupported domain.
27|Rapid Roos complexes and derived Witt data|The bounded-width commuting-differential nullhomotopy is guarded by the actual domain. Necessary W3 relations and nonzero cotangent H-minus-one do not establish full Witt initiality or a solid limit bridge.
28|Deck transitions and periodic anisotropic domains|The actual retained nerve has1242 transitions,1774 triples and258 fourfold checks. The D4 pullback changes the anisotropic metric; it is not a degree255 isometry.
29|K3 topological complement and compiler marking|The previous missing rank16 complement is now constructed integrally as a Betti lattice. Ordered original radical generators, discriminant gluing and literal period/KS marking remain.
30|Planar entropy obstruction with a native finite observation|The zero-entropy argument applies to recurrent smooth weighted-area-preserving planar flows with a global Morse streamfunction. It is not a no-go for every force or clock.
31|C11 full level-one de Rham cup and Frobenius|All ten Cech classes, cup pairing and F,V matrices are explicit with3-adic unit determinant. Level-one data do not supply the full crystalline tower or original Betti comparison.
32|Cap-trace test on an actual perfect kernel|The non-graph ideal kernel passes the low-Ext gate but fails nonzero tau and full18 support. A relative equivalence does not manufacture the missing transcendental coefficient.
33|Picard and extension mixed deformation family|The actual Poincare theta family integrates512 by20 mixed directions. The three original normal lifts and mixed S-deformations remain separate.
34|Geometric matrix module and complex martingale heat|The changed module has an exact CP state/expectation/generator square. Infinite martingale expectations must exhaust the receiver with eigenvalues tending to infinity; finite sums require their terminal term.
35|Evolved quantum cusp and no initial dissipation atom|The relative floor controls entropy in L1 and gives positive-time production. First differences use0<a<min(1,t/2); the larger fractional-domain range is a separate statement. The inherited scalar identity is still an input.
36|Original force strips and traction-preserving gluing|Velocity and traction both must match. Resetting traction inserts a delta-force; unchanged positive force prevents periodic stress gluing.
37|Reverse nonabelian correspondence onto original periods|Eighty degree-one Heisenberg collapses and four tori give the actual H3 identity84. H0 rank84 and H1/H2 rank172 show this is not graded equivalence or an original H1 producer.
38|Bestvina Brady path kernel and original word guards|The chosen cone-on-path kernel is a marked RAAG with exact resolution. Finite-support equivariant augmentation splitting still fails; new recorder contractions do not erase the original commutator charge.
39|Original residues and secondary nonabelian detectors|The80 extra classes are actual residues. Defined degree-one triple Massey products on original H1 contain zero; reverse nilmanifold detectors do not become original triple products.
40|Exact native biased selector and full inverse|The324-state38-bit producer retains a conditional4/9 bit with two native macros and full inverse. Native macro time is not a proved physical first-passage clock.
41|Global compactified atom optimum|The supporting polynomial proves uniqueness over all compactified positive-atom probability laws for the old three-observer objective. An atom at infinity prevents finite-valued attainment.
42|Prime-three collapse of the original puncture carrier|Supersingular A[3] has length81 but one geometric point at characteristic3; the80 geometric puncture directions collapse. This blocks that specialization, not every new characteristic-zero donor.
43|Cup idempotent on a changed product Jacobian|The diagonal inverse-two addition correspondence has H1 rank10 and NS image25 in ambient100 with only2 denominators. The product receiver differs from the original disjoint NS14 target.
44|Guarded changed-language rational compilation|Hash/Hua multiplication and principal-log seam semantics are actual guarded computations in the declared changed language. They do not compile exp(1) into the unchanged primitive language.
45|Fixed-expectation coupled NPT descent|Two directions decrease the ratio for every lambda>=17/10 while preserving the full243-dimensional expectation and NPT. This does not determine the global entropy constant.
46|Original marks and mixed cup comparison|The actual85 by84 geometric period identity and mixed third homotopies are supplied. A metric-preserving subdivision does not become a quotient DGA because its Serre diagonal fails descent.
47|Divisor product outside the norm class reaches index one|A Frobenius-fixed product divisor descends over F2 and gives exact index1. The old norm-class minimum2 remains valid; H1 and characteristic3 transport are not supplied.
48|Necessary Witt relations and cotangent negative degree|The71 V-squared identities give ten new ordinary differential relations and Smith factors2^32,4^6,8^2 per constant basis. Necessary projection relations do not prove universal Witt initiality.
49|Native finite law and diffuse Gamma separation|One actual bit and same-copy damped observers coexist. Finite output has total variation distance1 from a diffuse law; no exact Gamma DAG access follows.
50|Translated C11 cycles and a new rational two-torsion class|The1474 translates are classified within their subgroup. Only five times the new translation difference is proved exact order2 over F3; the unmultiplied difference has upper bound10.
51|Prime-five compatibility after changing the Chow target|The changed product projector preserves diagonal order5 with denominators only at2. It resolves that changed receiver, not the old NS14 integrality conflict.
52|Original graded geometry and weighted Hodge domains|The punctured carrier has all original graded ranks and mixed weights3/4. Linking forms are L2 for beta>2; minimal d/Hodge graph approximation needs beta>=4. Flat residue-integrable power weights have unbounded negative curvature.
53|Fold scheduling and higher relation fidelity|AB and BA can share endpoints while retaining different full histories. Coupled word attachments and signed bar corrections are supplied on declared cells; endpoint observation alone is insufficient.
54|Order-three fixed count and unresolved total|Exact factorization gives153863168 in the37-variable fixed system. The61-variable total remains unresolved after a600-second resource stop, not proved absent.
55|Work2 periods and Cayley Menger coordinates|The original324-vector has all85 periods evaluated on actual geometric cycles. The marked chain-vector Gram determinant is not automatically a geometric polarization or an optimal arbitrary-phase metric.
56|Retained forest choices and metric incompatibility|Two actual integral contractions share an image and have different kernels. PQ=Q and QP=P forbid one positive metric making both orthogonal.
57|Same-prime curve relations and expanded torsion target|The Pontryagin relation classifies the retained translates and the new5-times difference yields an independent order2 target. All rational Chow images vanish for these torsion classes.
58|Integral Cech bar cocycles and orientation|Exact transition and cocycle checks hold on the specified retained seam support, with anisotropic periodic domain guards. They do not provide an unbounded universal nerve.
59|Finite geometric matrix representation|Unitary transport supplies the actual finite tail units and anisotropic9A_h+81A_v generator with normalized state. It changes the scalar carrier and supplies no infinite AF embedding into fixed M81.
60|Marked subdivision quotient and failure of cup descent|The positive256-origin quotient retains all85 marks with rank84, but its H3 rank is259. The null/retained character pairing6 proves the fine Serre diagonal does not descend.
61|Exact marked Gram and Cayley Menger determinant|The84 independent chain marks have Gram determinant2^56*3^116 and Cayley-Menger determinant minus2^140*3^116. Degree-scaled positive metrics restore isometry only after relaxing flat-prism commutation.
62|Haar conditioning in a geometric matrix module|Actual finite units, state and generator squares now exist on the changed module. Alternating-expectation memory persists; finite terminal terms and infinite exhaustion remain required.
63|Signed bar coherence with a retained second path|The strict finite evaluator has actual positive-degree outputs; written obstruction induction gives all finite conilpotent arities. Analytic completion, Floer realization and physical stationary weights remain absent.
64|Gamma Mellin continuation and removable zeta values|The shifted AF evaluator uses the Hilbert trace minus its kernel. Written removable values and the separately chosen mass-metric PB residue do not identify normalized PF or physical traces.
65|Native observer law and physical history|One finite native4/9 observation has a full inverse. More iid bits need more retained atoms; a regular clock cannot produce the anchored Brownian quadratic variation.
66|Cup-compatible minimal NS target and odd retained choices|The integral disjoint graph retract reaches NS25 with H1 rank10 after changing NS14. Odd scalar-component idempotents retain NS14 and distinct kernels but every nonzero member fails full cup compatibility.
67|Actual conditional bins and scalar core obstruction|The36-bin source operator has exact eigenvalues0,4,8,30,54 and state isometry. Its jumps fail smooth H1 and scalar functions cannot contain a faithful M2 algebra.
68|C13 translated cycles and unchanged functionals|The26 translates obey the same-prime relation and retain the exact order13 cycle with43 functionals unchanged. This does not produce original CM15 H1 maps.
69|Parity obstruction beyond elliptic retracts|Every F3 divisor pairs evenly with the specified pushed C7 Abel translates on the actual quotient. The argument does not exclude arbitrary F3 curves.
70|Survival form convergence and chosen mass-metric residue|The unitary comparison identifies closed quadratic-form domains, not full generator domains. Linear terminal and logarithmic burn buffers yield norm-resolvent convergence; the canonical PB residue equals the law only for the explicitly chosen mass metric.
71|Shifted AF zeta and modular order independence|The meromorphic continuation has real poles2,1 and simple nonreal lattice poles; nonpositive real candidates cancel. The bounded API still rejects those removable points. Modular/gauge commutation is independent of mutual expectation commutation.
72|Sharp retained mark sets and DPP guard hierarchy|The sharp proper mark counts are81,4,3 under successive orthogonal, unital and positive guards. The complement DPP chooses80-element subsets of81 vertices; signed and conditional projections retain explicit cup and chain defects.
73|Integral coupled word transfer and Bockstein check|Declared u^m,(uv)^n attachments transfer to the exact upper triangular matrix with full-word F2 cups. The second word changes the original faces even at m=n=1; physical realization remains separate.
74|Actual AF copy-order classification and strict expectation checker|The720-order classification is exact on all four endpoint types. The fraction36/625 counts finite independent order choices, not PF probability. Common-domain all-stage results require the order criterion at every stage.'''
notes={};titles={}
for line in NOTES.splitlines():
 n,title,note=line.split('|',2);notes[int(n)]=note;titles[int(n)]=title
assert set(notes)==set(range(1,75))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args();assert a.root_adjudicated
 paths={'analytic':'analytic/per-test-results-v1.json','geometry':'geometry/per-test-results-v1.json','integral-history':'integral-history/proposed-records-v1.json','root':'root/per-test-results-v1.json'}
 proofs={'analytic':['analytic/primary-proofs-v1.md'],'geometry':['geometry/geometry-derivations-v1.md'],'integral-history':['integral-history/derivations-v1.md'],'root':['root/af-order-derivation-v1.md','root/shifted-af-zeta-derivation-v1.md','root/marked-observation-derivation-v1.md','root/receiver-transfer-derivations-v1.md']}
 reviews={lane:D+('review-analytic'if lane=='analytic'else'review-geometry'if lane=='geometry'else'review-integral-root')+('/advisory-v1.json'if lane=='geometry'else'/advisory-packet-v1.json')for lane in paths}
 for p in reviews.values():pin(p)
 primary={};assignment={};refs={}
 for lane,p in paths.items():
  ass=read(H+'assignment-'+('root-cantor'if lane=='root'else lane)+'-v1.json')
  for t in ass['tests']:assignment[t['ordinal']]=t
  for i,c in enumerate(read(D+p)['records']):
   n=c['ordinal'];assert n not in primary;primary[n]=(lane,c);refs[n]=dict(manifest=pin(D+p),json_pointer='/records/'+str(i),full_record_preserved=True)
 assert set(primary)==set(range(1,75))
 aq={r['ordinal']:r for r in read(D+'review-analytic/per-claim-verdicts-v1.json')['rows']}
 iq={r['ordinal']:r for r in read(D+'review-integral-root/per-record-review-v1.json')['records']}
 ac=read(D+'review-analytic/required-precision-addendum-v1.json')['corrections']
 ic=read(D+'review-integral-root/qualification-register-v1.json')['qualifications']
 text='# Theory396 root mathematical adjudication\n\nRoot has read the current derivations, exact and interval receipts, source applications and independent reconstructions. The decisions below admit bounded written results with their actual receiver and coefficient/domain/variance guards. They do not close any of the63 broader commitments or15 benchmark hard gates. Automatic promotions remain zero. Selectively reconstructed computations are distinguished from written proofs; no full formal proof is inferred. Separately callable checker admission requires its own runtime review.\n\n'
 text+='The original graded95 now has an actual punctured abelian-surface carrier with weights3 and4. That result is neither compact pure-Hodge geometry nor the missing CM15 surface H1 maps. The K3 rank16 coinvariant signature(2,14) is a Betti result. The log compactification obstruction requires a smooth projective divisorial/SNC boundary; U itself has a nowhere-vanishing volume form. Homology invariant projection3Z^4 must not be transferred to the saturated cohomology invariant lattice.\n\n'
 text+='\n'.join(f'{n}. **{titles[n]}.** {notes[n]}'for n in range(1,75))+'\n'
 freeze(H+'mathematical-adjudication-v1.md',text)
 rows=[];decisions=[]
 for n in range(1,75):
  lane,c=primary[n];t=assignment[n];receiver=c.get('actual_changed_receiver',c.get('actual_receiver'));statement=c['statement'];remaining=c['remaining_operand'];nxt=c['next_exact_test']
  guards=strings(c.get('guards',[]))+strings(c.get('inherited_guards',[]))+[notes[n]]
  depth='Independent geometry proof inspection and exact reconstruction at the depths stated in the pinned review; no full formal verification.'
  if n in aq:
   q=aq[n];depth=q['verdict']+': '+q['reviewed_result']+' '+q['depth_limits_and_guards'];guards.append(q['depth_limits_and_guards'])
  if n in iq:
   q=iq[n];depth=q['review_depth']+': '+q['review_conclusion'];guards+=q['limitations']
  for q in ac:
   if n in q['tests']:guards.append(q['required_text']);statement+=' '+q['required_text']
  for q in ic:
   if n in q['affected_tests']:guards.append(q['correction'])
  if n in [2,3,7,22,37,39,42,52,55]:
   statement=statement.replace('rules out an effective log Calabi-Yau boundary for this U','rules out an effective log Calabi-Yau boundary on a smooth projective divisorial/SNC compactification of this U').replace('effective-logCY obstruction','effective-logCY obstruction for smooth projective divisorial/SNC compactifications')
   guards+=['U has trivial canonical bundle and a codimension-two compactification in A. Only smooth projective divisorial/SNC log compactifications are excluded.','Translation-invariant homology projects to3Z^4; invariant cohomology is the saturated first-four lattice. The average has denominator3 in both dual actions.']
  if n in [23,29]:statement+=' The signature is (2,14); these are Betti cycles, not a wholly algebraic lattice or an automatically complete transcendental lattice.'
  if n==2:statement+=' The power-three obstruction uses a target intermediate object with no preimage; the earlier winding-e0 loop-only no-lift witness is withdrawn.'
  if n==13:statement=statement.replace('Its fifth residue is rigorously disjoint from the literal law.','The fifth residue is rigorously disjoint from the literal law on those800 certified boxes.')
  if n in [6,40]:guards.append('Mass1/324 is unconditional; each selector has conditional mass1/9 within its graph-pair fibre.')
  if n in [3,7]:guards.append('The displayed radial map is continuous piecewise rational; any PL label in the primary evidence is superseded.')
  if n==72:guards.append('The rank80 complement DPP selects80-element subsets of81 vertices.')
  evidence=list(c.get('evidence',[]))+[pin(D+p)for p in proofs[lane]]+[pin(reviews[lane]),pin(H+'mathematical-adjudication-v1.md')]
  if n in aq:evidence.append(pin(D+'review-analytic/required-precision-addendum-v1.json'))
  if n in iq:evidence.append(pin(D+'review-integral-root/qualification-register-v1.json'))
  if n in [1,2,55]:evidence.append(pin(D+'review-integral-root/wall-upper-and-groupoid-v1.json'))
  unique=[]
  for e in evidence:
   p=pin(e['path']if isinstance(e,dict)else e)
   if p not in unique:unique.append(p)
  parents=c.get('parents')or t['missing_registered_producer']['registered_commitment_ids']
  tr=dict(manifest=pin('campaign-code/theory395/root/successor-test-portfolio-v1.json'),json_pointer='/tests/'+str(n-1),full_record_preserved=True)
  consumed=list(dict.fromkeys(c.get('consumes_record_ids',[])+t['consumes_record_ids']))
  r=dict(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory396',id=c['id'],ordinal=n,title=titles[n],lane=lane,integration_lane=lane,actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=list(dict.fromkeys(guards+[remaining])),candidate_guards_preserved=c.get('guards',[]),consumes_record_ids=consumed,parents=parents,test_ordinals=[n],source_action_ordinals=t['source_action_ordinals'],full_original_record_refs=[refs[n]],original_candidate=refs[n],full_inherited_test_ref=tr,current_receiver_ref=t.get('current_scoped_input_ref'),inherited_receiver_description=t['actual_receiver'],inherited_receiver_reference=tr,historical_inherited_hostile_controls=t.get('inherited_hostile_controls',[]),historical_controls_not_reasserted_as_current=True,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict=notes[n],independent_review_depth=depth,semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,callable_services={63:['t396-concurrent-signed-bar'],71:['t396-shifted-af-zeta'],74:['t396-actual-af-expectations']}.get(n,[]),callable_service_admission='Separate runtime/root contract required',no_global_formal_proof_inferred=True,written_proof=pin(D+proofs[lane][0]),evidence=unique)
  assert r['actual_receiver']and r['parents']and r['remaining_operand'];rows.append(r)
  decisions.append(dict(ordinal=n,decision='admit-scoped-with-guards',root_reason=notes[n],independent_review=pin(reviews[lane]),actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=r['guards']))
 freeze(H+'selected-clause-decisions-v1.json',dict(schema='Theory396RootClauseDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=decisions,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md')))
 freeze(H+'selected-records-input-v1.json',dict(schema='Theory396RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,fresh_reviews=[pin(p)for p in sorted(set(reviews.values()))],root_decisions=pin(H+'selected-clause-decisions-v1.json')))
 print('Root admitted74 scoped written records with explicit review corrections; separate runtime admission remains required.')
if __name__=='__main__':main()
