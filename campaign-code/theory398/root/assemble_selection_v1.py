"""Serialize root's manually reviewed Theory398 decisions; never infer authority from search."""
from pathlib import Path
from hashlib import sha256
import json,copy,argparse
R=Path(__file__).resolve().parents[3];D='campaign-code/theory398/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,v):
 b=v.encode()if isinstance(v,str)else(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists():assert q.read_bytes()==b,p
 else:q.write_bytes(b)
TITLES={int(l.split('|',1)[0]):l.split('|',1)[1]for l in(R/H/'selection-titles-v1.txt').read_text().splitlines()}
QUAL={
 4:'The augmented cellular action does not supply based nonabelian or group-ring Fox coherence. On H3(G), the transfer G to Q8 followed by inclusion Q8 to G is multiplication by15; the reverse English order in one sealed receipt is corrected here. The one-dimensional Chow character intertwines a coefficient Galois action, not the degree-three Frobenius isogeny.',
 9:'The negative leading Taylor coefficients are certified inputs. The full epsilon remainder and amplitude cube are unbounded; the resulting saddle remains a candidate, not an admitted saddle theorem.',
 13:'The family contains a fibre at the exact original regular pair because the corrected enclosure contains that pair. A requested rational pair names its own fibre, not the exact original values. Only the additive servicev2 is eligible for admission. The seventh-residue exclusion is branch-scoped.',
 26:'Use the uniform-in-tail product-I-adic seminorm topology on c0 and a common denominator, followed by the declared inductive limit. Coordinate-product topology makes the summation projection discontinuous; the weaker weighted tail completion admits nonsummable constants.',
 27:'The cone equivalence requires the same uniform-tail topology and actual vertical transition commutation. The same-row xi-to-xi-cubed failure supplies no obstruction to every h-changing correction.',
 35:'The positive floor is for the normalized matrix profile in the fixed reducing M6 corner. The full M9 floor remains zero; no uniform spatial lower bound for the scalar cusp density is asserted.',
 54:'The two complete counts use the same solver algorithm with changed tie order and exact complement symmetry. The independent brute-force slice checks are bounded; they are not a third full recount.',
 61:'The capacitance obstruction uses the full finite-energy trace domain on the connected carrier, locally Euclidean metric, scalar radial density rho=c r^alpha with alpha>2. The inherited minimal flux core separately requires alpha>=4. Nonradial, vector-valued, barrier, nonlocal or changed-domain realizations are not excluded.',
 66:'This is an additive correspondence action on actual order-five CH1 classes of J11 cubed. It is not a Chow ring action, original cup/Bockstein identification, H1 map, or physical coefficient/state map. Coefficient Galois -I differs from arithmetic Ad(diag(2,3)).',
 69:'The Tate-backed finite-congruence enumeration is a written existence/termination strategy only for compatible primes ell different from the characteristic. No effective equations, degree bound, p-primary or crystalline termination is supplied.',
 70:'The 5/4 buffer establishes Mosco and strong-resolvent convergence under the inherited density/core hypotheses. The old31/20 norm-resolvent result remains separate; no optimal necessity threshold follows.',
 71:'The block-end form has a strictly smaller form domain. Its Hilbert heat has t-squared liminf zero. The original zeta/heat continuation service cannot be reused for this changed operator without proof.',
 72:'Positive means entrywise nonnegative and row-unital in the literal oriented-cell basis. Fixing all81 boundary-mark columns forces identity even without idempotence; strict entrywise positivity is not the intended hypothesis.',
 73:'All120 strict augmented actions transfer to the reduced integral complex with explicit pair homotopies;13924 composition defects remain nonzero. This gives coherent nonstrict action, not a strict reduced representation or group-ring Fox realization.',
 74:'The proper amenable receiver is c0(F2) tensor A, hence nonunital and nonsimple, with moving original corners and no invariant state. The invariant semifinite sum is a weight, not the normalized PF state or a trace. This does not realize the source unital/simple action.'}
STATE='The geometric module uses Phi_W(X)=integral phi(W* X W), conjugated generator and graph domain. The untwisted product state cannot be substituted for arbitrary W. Scalar inclusion is one-way; original H/E81/Fock and physical clocks remain separate.'
for n in [10,12,28,34,58,59,62,67]:QUAL[n]=STATE
HODGE='The literal K3 has Picard rank18 and primitive Neron-Severi rank17. The actual new E+ times Eomega donor and perfect kernel are admitted by the written Hodge proof. Original eighteen independent primitive rows are incompatible with this surface; a17-row reformulation and a genuine Picard19 carrier are distinct successor questions. Original integral marking, Ext, full-p and mixed Atiyah requirements remain.'
for n in [23,24,29,32,33]:QUAL[n]=HODGE
INTRO='''# Theory398 root mathematical adjudication

Root admits the receiver-local results below after reading the current primary packets and three fresh skeptical reviews. Authority is written mathematics with the explicitly identified exact or interval reconstructions. No global Lean proof, native search constructor, whole original binding, broad parent or standing benchmark hard gate is inferred. Automatic promotions remain zero. Search exposed candidates; it did not decide these claims. Historical proofs, rejected labels and failed paths stay immutable.

The actual K3 construction is a substantive geometric compiler advance. The resolved degree-six product cover gives a cycle to E+ times Eomega with nonzero trace -2c^2 omega+ wedge omegaomega. E+ has nonintegral j=-3472875/4 and is non-CM; Eomega has CM by Q(zeta3). Their connected Hodge group is SL2 times the CM torus: its derived group contains SL2, and its torus projection is surjective. Consequently their rank-four tensor is simple, with Hodge endomorphism field Q(zeta3). The prior Picard lower bound and nonzero cycle identify T(S) with this tensor, proving Picard rank18. The cycle and its CM translate span the entire local rational two-dimensional Hodge-Hom. Proper pushforward of O_Y is perfect on the smooth target; its first nonzero Chern character is the codimension-two cycle. This is an actual nonzero kernel on a compatible donor, with the original full object/Ext/marking obligations retained. It cannot satisfy eighteen independent primitive algebraic rows on a rank-seventeen primitive NS lattice.

The actual arithmetic receiver now has full augmented integral quotient actions and a projective10-to-adjoint3 modular cover with a seven-dimensional nonsplit syzygy. Root's integral Smith SDR retains diag(5,5,15) and nine free H2 directions, with nonzero composition defects and explicit coherent homotopies. Actual F9 order-five Abel-curve differences give three independent CH1 axis classes on J11 cubed; proper push-pull matrix units realize the full adjoint action there. This new additive cycle target is distinct from the original single-J11 state, cup, H1 and characteristic-zero Hodge targets.

For Work2 and object-per-dimension, the actual released chamber reaches the next certified dual wall1783.3143519350467. The central61 fibre count is120497512448, with13422918400 orbits and exact stabilizer strata. The independent review reconstructs the positive chamber and sector controls; endpoint maximality additionally uses the saved exact PPL optimization, and the second complete enumeration is a changed-order use of the same counter. These limitations remain visible. The integral175-generator retract removes the old complement's denominator obstruction while preserving its distinct rational choice and the failed fine Serre cup descent.

Two exact restrictions sharpen the metric frontier. The finite Work2 flux capacitance has2916 zero off-diagonal pairs, whereas the specified connected radial smooth scalar trace problem has strictly negative off-diagonal capacitances. Equality is therefore excluded in that class. Separately, a nonnegative unital matrix fixing all literal boundary marks is identity by equality in the squared-distance convexity identity. Changed markings, network limits, signed maps, nonlocal/vector-valued metrics and other domains remain live questions.

For the analytic lane,64 positive five-scale boxes match six right Mellin residues and both requested regular values;112 independently checked gluing edges identify a continuous locally unique branch. The exact original regular pair is enclosed, so one fibre matches it, while a rational service request is not identified with that pair. Seventh-residue failure remains uniform on this branch. The additivev2 fixes the misleading original service labels. The tail cone retains both kernel and cokernel only with uniform-in-tail I-adic seminorms and common denominators. Scalar PF retractions require the conjugated state Phi_W. Leading phase curvature does not establish a full saddle, a rank-two contact cluster is not a simple eigenvalue, and the improved5/4 survival buffer supplies strong rather than norm resolvent convergence.

The actual block AF repair commutes with the declared action and conditional filtration but changes the form domain and normalized heat envelope. The proper amenable c0(F2) tensor A construction changes unitality and the invariant-state situation. Original faithful PF action and original Hilbert heat services remain distinct. These are mathematical costs of changed receivers, not missing bookkeeping.

Every current family below carries its actual receiver, proof and review pins, original residual and next exact test. Paper applications retain their source hypotheses and coefficient/domain/variance guards. Separately callable services require the independent runtime review and explicit root registry admission. Their receipt families are not independent training data or native constructors.
'''
def main():
 p=argparse.ArgumentParser();p.add_argument('--root-adjudicated',action='store_true');a=p.parse_args();assert a.root_adjudicated
 paths={'analytic':'analytic/per-test-results-v1.json','geometry':'geometry/per-test-results-v1.json','integral-history':'integral-history/proposed-records-v1.json','root':'root/cantor-candidate-results-v1.json'}
 proofs={'analytic':['analytic/primary-proofs-v1.md'],'geometry':['geometry/geometry-derivations-v1.md','review-geometry/review-v1.md'],'integral-history':['integral-history/derivations-v1.md'],'root':['root/marked-metric-and-linking-derivations-v1.md','root/arithmetic-flow-and-chow-derivations-v1.md','root/af-block-and-amenable-carrier-v1.md']}
 # Optional review filename differs across teams; packet always contains the exact written review.
 proofs['geometry']=['geometry/geometry-derivations-v1.md']
 reviews={'analytic':'review-analytic/advisory-packet-v2.json','geometry':'review-geometry/advisory-packet-v1.json','integral-history':'review-integral-root/advisory-packet-v1.json','root':'review-integral-root/advisory-packet-v1.json'}
 qpaths={'analytic':'review-analytic/per-test-review-v1.json','geometry':'review-geometry/per-family-review-v1.json','integral-history':'review-integral-root/family-assessments-v1.json','root':'review-integral-root/family-assessments-v1.json'}
 qs={}
 for lane,path in qpaths.items():
  j=read(D+path);ls=j['rows']if'rows'in j else j['records']if'records'in j else j['assessments'];qs[lane]={r.get('ordinal',r.get('test_ordinal')):r for r in ls}
 current={};ass={};refs={}
 for lane,path in paths.items():
  for t in read(H+'assignment-'+('root-cantor'if lane=='root'else lane)+'-v1.json')['tests']:ass[t['ordinal']]=t
  for i,c in enumerate(read(D+path)['records']):
   n=c.get('ordinal',c.get('test_ordinal'));assert n not in current;current[n]=(lane,c);refs[n]=dict(manifest=pin(D+path),json_pointer='/records/'+str(i),full_record_preserved=True)
 assert set(current)==set(range(1,75))==set(TITLES)
 # A separately frozen root-adjudicated surprise input can extend the current executed frontier.
 extra=read(H+'surprise-selection-v1.json');assert extra['root_adjudicated']is True and extra['automatic_promotions']==0
 assert len(extra['records'])==1 and extra['records'][0]['ordinal']==75
 note=INTRO+'\n\n'+'\n\n'.join(str(n)+'. **'+TITLES[n]+'.** '+current[n][1]['statement']+' '+QUAL.get(n,'')for n in range(1,75))+'\n\n75. **'+extra['records'][0]['title']+'.** '+extra['mathematical_adjudication']+'\n'
 freeze(H+'mathematical-adjudication-v1.md',note);math=pin(H+'mathematical-adjudication-v1.md');rows=[];decs=[]
 for n in range(1,75):
  lane,c=current[n];t=ass[n];q=qs[lane][n];receiver=c.get('actual_changed_receiver',c.get('actual_receiver'));statement=c['statement'];remaining=c.get('remaining_operand',c['next_exact_test']);nxt=c['next_exact_test']
  qualification=q.get('necessary_qualification',q.get('required_guard',q.get('mandatory_qualification','')))
  verdict=q.get('finding',q.get('independent_review',q.get('mathematical_assessment','')))
  depth=q.get('review_authority',q.get('authority','reviewed-written-mathematics'))
  if n in [2,3,16,37,39,46]:receiver+=' Current construction also uses the explicitly changed relative-cell or split linking-sphere receiver; the original receiver description is retained as a target, not silently identified.'
  if n in [10,12,28,34,58,59,62,67]:receiver+=' Conjugated PF state Phi_W and transported generator/domain.'
  if n==23:statement=statement.replace(', subject to independent review','; independently reviewed with the explicit Hodge-simplicity argument')
  if n==72:statement=statement.replace('entrywisepositive','entrywise nonnegative').replace('arepositiveandselfadjoint','are nonnegative and self-adjoint')
  if n==13:statement='A positive five-scale family matches normalization, six right Mellin residues and each requested regular pair throughout64 certified parameter cells. The family contains a fibre at the exact original pair; the seventh residue excludes this entire certified branch. Independent112-edge intersection checks glue the locally unique family.'
  if n==4:statement=statement.replace('and Frobenius.','and the declared coefficient Galois action.')
  guards=list(c.get('guards',[]))+[qualification]+([QUAL[n]]if n in QUAL else[])+[remaining]
  guards=list(dict.fromkeys(g for g in guards if g))
  if n in [23,24,29,32,33]:guards.append('The full local two-dimensional rational Hodge-Hom is represented by the new cycle and its CM translate; integral ordered cycles and the original source target remain separate.')
  evidence=[]
  for e in list(c.get('evidence',[]))+[pin(D+p)for p in proofs[lane]]+[pin(D+reviews[lane]),pin(D+qpaths[lane]),math]:
   z=pin(e['path']if isinstance(e,dict)else e)
   if z not in evidence:evidence.append(z)
  if n in[23,24,29,32,33,66]:
   z=pin(D+'review-geometry/advisory-packet-v1.json')
   if z not in evidence:evidence.append(z)
  tr=t.get('full_inherited_question_and_guards_ref',t.get('full_test_ref'));assert tr
  parents=c.get('parents')or t['missing_registered_producer']['registered_commitment_ids']
  r=dict(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory398',id=c['id'],ordinal=n,title=TITLES[n],lane=lane,integration_lane=lane,actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=guards,candidate_guards_preserved=c.get('guards',c.get('inherited_guards',[])),candidate_guards_are_historical=True,consumes_record_ids=list(dict.fromkeys(c.get('consumes_record_ids',[])+t['consumes_record_ids'])),parents=parents,test_ordinals=[n],source_action_ordinals=t['source_action_ordinals'],full_original_record_refs=[refs[n]],original_candidate=refs[n],full_inherited_test_ref=tr,current_receiver_ref=t.get('current_scoped_input_ref'),inherited_receiver_description=t['actual_receiver'],inherited_receiver_reference=tr,historical_inherited_hostile_controls=t.get('inherited_hostile_controls',[]),historical_controls_not_reasserted_as_current=True,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict=verdict,independent_review_depth=depth,semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,callable_services={13:['t398-five-scale-thorin-certificate'],60:['t398-integral-linking-cycle']}.get(n,[]),callable_service_admission='Separate reviewed runtime/root contract required',no_global_formal_proof_inferred=True,written_proof=pin(D+proofs[lane][0]),current_guard_adjudication=math,evidence=evidence)
  assert receiver and parents and remaining;rows.append(r);decs.append(dict(ordinal=n,decision='admit-scoped-with-guards',root_reason=verdict,independent_review=pin(D+reviews[lane]),current_qualifications=guards,actual_receiver=receiver,remaining_operand=remaining,next_exact_test=nxt))
 er=copy.deepcopy(extra['records'][0]);er['current_guard_adjudication']=math;er['evidence'].append(math);rows.append(er)
 freeze(H+'selected-clause-decisions-v1.json',dict(schema='Theory398RootClauseDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=decs+[extra['decision']],mathematical_adjudication=math))
 freeze(H+'selected-records-input-v1.json',dict(schema='Theory398RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,fresh_reviews=[pin(D+p)for p in sorted(set(reviews.values()))],root_decisions=pin(H+'selected-clause-decisions-v1.json')))
 print('Root selected75 scoped results; two callable candidates still require runtime/root admission.')
if __name__=='__main__':main()
