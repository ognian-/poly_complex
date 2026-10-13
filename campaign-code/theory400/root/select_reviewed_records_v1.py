"""Explicit root adjudication of current fields; old candidate records stay pinned."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory400';H=D/'root'
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def relative(v):
 if isinstance(v,dict):return {k:(str(Path(x).relative_to(R))if k=='path'and isinstance(x,str)and x.startswith(str(R)+'/')else relative(x))for k,x in v.items()}
 if isinstance(v,list):return[relative(x)for x in v]
 return v
oldp=R/'campaign-code/theory399/root/selected-records-input-v4.json';oldby={r['ordinal']:r for r in read(oldp)['records']}
mp=pin(H/'mathematical-adjudication-v1.md')
reviews={'analytic':pin(D/'review-analytic-root/advisory-review-packet-v2.json'),'integral-history':pin(D/'review-integral-root/advisory-packet-v1.json'),'geometry':pin(D/'review-geometry-finish/advisory-packet-v1.json')}
receiver={
1:'Original Work285-by324 integer period matrix, affine original periods p(t), weights1+(j mod3)/5, lexicographic radius/weighted-quadratic optimization over all243 currently allowed sectors; new active13minus branch on the certified capped interval.',
2:'All16 character-indexed original periodic-three cubical four-torus three-skeleton complexes, P_m:C(chi^m)->C(chi), and literal168disk/166sphere characteristic maps. Original punctured-open and historical recorder comparisons remain separate targets.',
3:'Actual168disk fans and166 relation-sphere characteristic diagrams attached to the original retained components and twelve torus axes; these degree2 sphere boundaries are distinct from175degree3 linking representatives.',
4:'Actual principal5 kernel of SL2(Z[1/2]), literal22generators31relations, all120 outer-word/Fox maps, augmented integral Smith comparisons and actual mod5 cup. Unaugmented higher coherence remains separate.',
9:'Original rational angular center and amplitude cube with full two-generator diagonal spatial-phase variation on the unchanged jump form. Fixed-real negative direction and all-unitary/global problems remain separately typed.',
13:'Original time-five Thorin target and seven positive BetaPrime scales matching eight residues and four regular Mellin observers at1/2,1,3/2,2; one rigorously certified box covers the complete observer rectangle.',
14:'Actual original singular Thorin law, binomial-polynomial interval quantile oracle and independently integrated damped Stein source legs; finite fitted scale families are separate approximation receivers.',
37:'Connected original84-component receiver with retained tree intervals, now supplied with literal168disk/166sphere characteristic diagrams, all16fine characters and the new Work2 marked phase. Globaldiagonal and physicalobserver are still missing.',
40:'External shared typed DAG with actual original retained marker, rational operations, certified quintic inverse-CDF and guarded principal-Arg floor-J. Original stopped native words provide inputs, not new arithmetic instructions.',
41:'Original time-five Thorin target and the new seven-scale/eight-residue/four-observer chart; exact local squared-residual objective and full interval rectangle, without global branch or original-law identification.',
44:'External shared argument DAG with original marker, rational operations, algebraic quintic inverse and principalArg(-pi,pi] floor-J stratum, with retained addresses and resource limits; unchanged native operation language remains distinct.',
46:'All16 integral sign-character original fine complexes with power variance chi^m->chi, their actual torsion/free homology and relative characteristic words; metric and globalcellular K/L comparisons remain separate.',
55:'Original Work2 metric and all85periods on the new active13minus branch certified from2725.6652157996955 to2757.0689191390406; first original integer-box boundary967600/347 is later. Actual marked cable static energy and dynamic interior memory are separate comparisons.',
64:'Connected conservative compact weighted star with a common hub, shrinking legs and declared length weights; each positive original AF level has a specified reducing first-mode sector. This changes the original104436-dimensional zero eigenspace to one zero mode.'}
statements={
9:'The full two-generator diagonal spatial-phase mixed jump Hessian is uniformly positive on the actual amplitude cube with margin>.01169; mixed real/imaginary derivatives vanish. The finite-step quartic remainder is certified under max_i||theta_i||infinity<=1 (or corresponding rescaling of t).',
13:'One positive seven-scale interval box covers the complete four-observer parameter rectangle while matching eight residues. Independent reconstruction confirms contraction and invertibility; both the ninth coefficient and opposite tail reject whole-law equality on this branch.',
23:'The reduced actual correspondence satisfies CC^t=12Pi_W in rational Chow and C^tC/12 is idempotent: curve-motive identities and annihilation of exceptional divisor Tate terms provide the proof. Eight retained-choice anti-involution divisors supplement the old rational span.',
24:'Eight retained-choice anti-involution divisors complement the old rank10 span, giving NS_Q rank18 and a17-dimensional h-orthogonal target. The actual reduced normalization sheaf is simple; its full ch2 selfpairing144 implies Ext2=142+2Ext1>=142.',
32:'The actual reduced normalization pushforward is a simple sheaf, with fullch2 selfpairings48+48+48=144. Hence Ext2=142+2Ext1>=142 while HH_-2 hasdimension28; this kernel failssemiregularity. The Ext identity is asserted after sheaf concentration.',
41:'The new seven-scale/eight-residue/four-observer chart has a unique root in the certified positive box for every observer tuple in the complete interval rectangle. Its invertible Jacobian makes the specified squared-residual Hessian positive locally; the ninth coefficient and opposite tail exclude whole-law equality.',
64:'A connected conservative compact weighted star contains an m_j-dimensional reducing first-mode sector for every positive AF level. Its positive heat additionally includes odd harmonics and radial modes, and it has one zero mode. Full multiplicities may be larger; the comparison is with positive AF heat plus one zero, not full original AF heat.'}
remove={
1:['Post2725 primal transition, other phase cells and complete multiparameter/stabilizer fan.'],
2:['All-character original fine matrices, source historical signed polygraph and full discreteConduche comparison.'],
3:['Original relative-cell characteristic maps and global diagonal/coherence across168/166 attachments.'],
4:['Outer22generator word expressions and degree2cellular fillers are not yet computed.','All120outer cellular Fox maps, unaugmented Smith transport, explicit Q8coefficient1transgression and integral state/core comparison.'],
13:['Eighth target42583788527452160/569742484311 is excluded on this certified branch; no whole-law identity.'],
14:['Eighth target42583788527452160/569742484311 is excluded on this certified branch; no whole-law identity.','Actual original X inverse-CDF implementation, both fully native independent law legs and the complete joint derivative-tail comparison remain pending. The undamped source first-moment hypothesis fails.'],
37:['The local sphere model does not specify all original relative168/166attaching maps or a nonabelian observer.'],
41:['Eighth target42583788527452160/569742484311 is excluded on this certified branch; no whole-law identity.'],
46:['All-character fine matrices and global native parallel/metric/cup comparison.'],
64:['The interval receiver is killed sub-Markov with infinite length; Neumann restoration gives infinite zero-mode trace. It is neither original smooth closed isospectrality nor a PF-state map, and the K3 period is not an algebraic cycle.']}
extra={
1:['The endpoint2757.0689191390406 is a safe midpoint cap, not a dual or primal wall; first new box is967600/347 and needs new-sector testing.'],
2:['All16 fine matrices are delivered; historical signed polygraph/discreteConduche and global K/L remain.'],
3:['Characteristic words/fans are delivered; globalcellular diagonal, cellular-to-singular map and K/L are not.'],
4:['Outerwords and disks are delivered; unaugmented composition/Smith, Q8coefficient1 and original state/core remain.'],
9:['Finite t=10^-6 claim requires max_i||theta_i||infinity<=1; bounded phases without normalization can have U_t=I with positive Dirichlet energy.'],
13:['Ninth coefficient and opposite tail reject the current seven-scale branch; six-scale/eighth rejection belongs to the predecessor.'],
14:['Original-law bounded quantile oracle is delivered; N=81 midpoint error is a proved hypothetical-sampler bound, not81executed cells. String labels alone do not prove independent native streams.'],
17:['The vanishing is for total fibre classes through E3 constraints, not each component or arbitrary H1-producing surfaces.'],
20:['Literal moment Lagrangian normal rank7; equator reduction rank5 is a changedreceiver. Connection and Gram do not supply original physical/Floer transport.'],
23:['Rational Chow identity is reviewed; integral denominators, orderedPham marking,2/3 gluing and separatePicard19 remain.'],
24:['Algebraic maps exist after an O-basis choice; equations, period basis, fields and integraldegrees remain uncomputed.'],
29:['The retained O-basis gives algebraic existence, not effective coordinate maps or a primitive integralNSbasis.'],
32:['Serre identity uses the now-proved simple sheaf concentration; it is not asserted for arbitrary perfect complexes with negative Ext. Other compatible fullpobjects remain eligible.'],
37:['New characteristic maps are available, but no original nonabelian observer or globaldiagonal is inferred.'],
41:['Local positivity is for the specified residual objective inside this certified box; no global interior/collision/boundary minimizer classification.'],
45:['Positive diagonal spatial-phase Hessian and normalized finite-step estimate do not classify non-diagonal or coupled NPT stationary branches.'],
46:['All16fine matrices and192signed-power checks are current operands; globalnative/cup/metric comparison remains.'],
47:['Nonzero differential proves nonzero homomorphism. Zero differential flags are inconclusive about the homomorphism in characteristic3.'],
64:['Full eigenspace multiplicity is at least m_j; other harmonic/radial coincidences are not excluded. H_star>=1+H_AF,positive+extraodd; H_star tends1 while full original heat tends104436.'],
69:['Zero differential rows do not prove zero algebraic homomorphisms; integral Hom/degree, CRT2/5,delta7 and prescribedpair remain.']}
for n in [15,22]:extra[n]=['The service difference_orders lists n-1 differences from the first marked point; their lcm equals the all-pairs exponent, but the list is not all pairwise orders.']
extra[20].append('Normal Gram and connection use the local |q|<1 sphere chart and source-compatible signed ambient J; no single global tangent or normal coordinate frame is inferred.')
for n in [10,34,62,70]:extra[n]=['The O(epsilon) norm-resolvent constant depends on fixed decay parameter a; no uniformity as a->1 or changed maximal-domain equality is inferred.']
newrem={23:'Compute actual integral O-basis/map equations, ordered16Pham coordinates, primitive2/3gluing and polarization; construct integral Chow comparison and retain the separatePicard19 receiver.'}
newnext={23:'Make the retained B6->E maps effective, compute their divisor Gram and integral saturation, then compare the reviewed rational Chow projector with orderedPham/integral marking.'}
rows=[]
for lane,name in [('analytic','per-test-results-v1.json'),('geometry','per-test-results-v1.json'),('integral-history','proposed-records-v1.json'),('root-cantor','cantor-candidate-results-v2.json')]:
 p=(H if lane=='root-cantor'else D/lane)/name
 for i,r in enumerate(read(p)['records']):
  n=r['ordinal'];prior=oldby[n];g=r.get('guards',[]);g=[g]if isinstance(g,str)else list(g)
  removed=[x for x in g if x in remove.get(n,[])];g=[x for x in g if x not in remove.get(n,[])];g+=extra.get(n,[])
  rem=newrem.get(n,r['remaining_operand']);nxt=newnext.get(n,r['next_exact_test']);g=list(dict.fromkeys(g+[rem]))
  refs=[reviews[lane]]if lane!='root-cantor'else[reviews['analytic'],reviews['integral-history']]
  ev=relative(r['evidence'])+refs+[mp]
  statement=statements.get(n,r['statement'])
  if n==72:statement+=' Independent equitable refinement proves that each of the four joins requires identity81 to regain positive unital orthogonal metric commutation; further rank costs are2,1,3,2.'
  if n==74:statement+=' The actual RN action gives ||[L_X,U_s]1||²=b²/4 and relative entropy log3/2 with explicit monotone heat decay; a positive scalar clock cannot restore commutation.'
  orig=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
  q=dict(schema='Theory400RootSelectedScopedRecord-v1',id=r['id'],ordinal=n,title=r.get('title',r['id'].split('-',1)[-1].replace('-',' ')),campaign='Theory400',lane=lane,integration_lane=lane,record_kind='scoped-result',statement=statement,actual_receiver=receiver.get(n,r.get('actual_receiver',r.get('actual_changed_receiver'))),remaining_operand=rem,next_exact_test=nxt,guards=g,parents=prior['parents'],source_action_ordinals=prior.get('source_action_ordinals',[]),test_ordinals=[n],consumes_record_ids=[prior['id']],full_original_record_refs=[orig],original_candidate=orig,inherited_receiver_description=prior['actual_receiver'],current_receiver_ref=dict(manifest=pin(oldp),json_pointer=f'/records/{n-1}',full_record_preserved=True),evidence=ev,written_proof=mp,current_guard_adjudication=mp,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,independent_review_depth='Fresh family-specific review; exact independently reconstructed subfamilies are identified in its packet. Primary computations and written/source results do not acquire blanket independent or formal authority.',automatic_promotions=0,full_parent_closed=False,original_completion_tests_pending=True,native_composable=False,native_input_inferred=False,native_ports=0,semantic_executable=False,callable_services=[],callable_service_admission='Separate strict runtime review and root registry admission pending',no_global_formal_proof_inferred=True,status='ADMITTED-SCOPED-WITH-GUARDS',superseded_candidate_guard_text=list(dict.fromkeys(removed)),current_field_qualification=mp)
  assert q['actual_receiver'];rows.append(q)
assert len(rows)==75 and {r['ordinal']for r in rows}==set(range(1,76));rows.sort(key=lambda r:r['ordinal'])
out=dict(schema='Theory400RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,root_decisions=mp,fresh_reviews=list(reviews.values()),records=rows)
p=H/'selected-records-input-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,ensure_ascii=False,sort_keys=True)+'\n');print(json.dumps(pin(p)))
