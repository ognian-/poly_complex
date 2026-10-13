"""Root-selected current mathematical fields; frozen candidates stay unchanged."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory401';H=D/'root'
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def relative(x):
 if isinstance(x,dict):return {k:(str(Path(v).relative_to(R))if k=='path'and isinstance(v,str)and v.startswith(str(R)+'/')else relative(v))for k,v in x.items()}
 if isinstance(x,list):return[relative(v)for v in x]
 return x
oldp=R/'campaign-code/theory400/root/selected-records-input-v2.json'
old={r['ordinal']:r for r in read(oldp)['records']}
mp=pin(H/'mathematical-adjudication-v1.md')
reviews={lane:pin(D/path)for lane,path in [('analytic','review-analytic-root/advisory-packet-v1.json'),('geometry','review-geometry/advisory-packet-v1.json'),('integral-history','review-integral-root/advisory-packet-v1.json')]}
geom={r['ordinal']:r for r in read(D/'review-geometry/per-test-advisory-v1.json')['records']}
integ={r['ordinal']:r for r in read(D/'review-integral-root/per-test-adjudication-v1.json')['records']}
ar=read(D/'review-analytic-root/per-record-review-v1.json')
an={r['ordinal']:r for r in ar['analytic_records']+ar['root_records']}
repair=[pin(D/'continuity-review'/p)for p in ['applicability-proofs-v1.md','applicability-probes-output-v2.json','new-discovery-handoff-v1.json']]
prism=[pin(H/p)for p in ['swept-prism-seam-proof-v1.md','swept-prism-seam-output-v1.json']]
rows=[]
for lane,name in [('analytic','per-test-results-v1.json'),('geometry','per-test-results-v1.json'),('integral-history','proposed-records-v1.json'),('root-cantor','cantor-candidate-results-v1.json')]:
 p=(H if lane=='root-cantor'else D/lane)/name
 for i,candidate in enumerate(read(p)['records']):
  r=copy.deepcopy(candidate);n=r['ordinal'];prior=old[n];removed=[]
  if n in geom:
   fields=geom[n]['replacement_current_fields']
   removed=[g for g in r.get('guards',[])if g not in fields['guards']]
   for key in ('statement','actual_receiver','remaining_operand','next_exact_test','guards'):r[key]=copy.deepcopy(fields[key])
  guards=r.get('guards',[]);guards=[guards]if isinstance(guards,str)else list(guards)
  if n in integ:guards.append(integ[n]['qualification'])
  if n in an:guards.append(an[n]['review'])
  evidence=relative(r['evidence'])
  review_refs=[reviews[lane]]if lane!='root-cantor'else[reviews['analytic'],reviews['integral-history']]
  if n==35:
   guards.append('The support argument uses normal faithful conditional expectations and their positive-density extensions on the actual nested receiver; arbitrary nonnested generators are not covered.')
  if n==64:
   r['statement']=r['statement'].replace('The radial heat trace lies between its decoupled Dirichlet trace and that trace plus one, is compact, and has zeta holomorphic for Re(s)>1/2.','The radial heat trace lies between its decoupled Dirichlet trace and that trace plus one. The operator has compact resolvent and positive radial zeta holomorphic for Re(s)>1/2.')
   guards.append('The full star includes the finite base(4,314568), all odd harmonics and shared-pole radial modes. Compactness refers to the resolvent or heat operator, not to the scalar trace.')
  if n in (10,34,62,70):guards.append('The maximal-domain proof applies to the declared PB kernel/cylinder closure and its rapid-decay bounds, not arbitrary changed measures by source citation.')
  if n==31:
   r['statement']+=' Independent reduction identifies each scalar as a rational seed times a literal 3F2 at3/4; the proved 3-adic tail estimate remains necessary.'
   guards.append('The 3F2 re-expression does not identify complex and 3-adic branches, periods or physical states.')
   evidence.append(pin(D/'review-geometry'/Path(read(D/'review-geometry/advisory-packet-v1.json')['cross_line_discovery']['path']).name))
  if n==42:
   r['statement']+=' Their sum-of-pullbacks isogeny Phi has Phi*lambda_C=3lambda_product and degree27, with connected kernel of length27. The reverse norm Psi has cotangent rank1 and kernel Lie dimension2.'
   r['remaining_operand']='Determine the length27 kernel scheme and Dieudonne module, primitive elliptic Tate bases and polarized crystalline comparison, then construct the original complex-open or characteristic-zero comparison. The degree and polarization multiplier are completed inputs.'
   r['next_exact_test']='Compute the actual Dieudonne modules of Phi and Psi and the length27 kernel scheme, compare primitive Tate/crystalline bases, and test the original nearby-cycle/characteristic-zero map without copying the rank2+2+2 prime-to3 splitting to invariant differentials.'
   guards=[g for g in guards if g!='The3-primary kernel and integral polarization saturation are not computed.']
   guards.append('Kernel length27 and polarization multiplier3 are proved; its precise group scheme/Dieudonne structure and integral lattice comparisons remain. Phi and its reverse norm Psi have different variance; the cotangent rank1 statement concerns Psi.')
   evidence.append(pin(D/'review-integral-root/as-polarization-infinitesimal-check-v1.json'))
  if n==52:
   r['statement']+=' On the actual nonlinear chart x!=7, the full inverse third-jet square is exact; Jacobian-only acceleration/jerk fail, while the pulled-back connection repairs covariance. Its actual volume density normalizes the displayed Nambu triple to1.'
   r['remaining_operand']+=' Extend the full filtered jet and pulled-back connection across the original ruled overlaps and marked signed boundaries; the inverse chart requires X!=-7.'
   r['next_exact_test']='Extend the actual full third-jet and pulled-back connection square to the original ruled overlaps and marked signed boundaries, then compose its contragredient metric with anchored marks/cable memory. Select actual ordered K3 sections and test integral gluing separately.'
   guards.append('Full inverse jets and the Nambu bracket are local chart computations. The third derivative uses the pulled-back covariant derivative; determinant-line or Gaussian data alone supplies no global object or Hodge cycle.')
   evidence+=repair
  if n==66:
   r['statement']+=' The signed additive diagonal-coordinate cast fails positivity. Ad(P) is instead CPTP on a declared M6; diagonal conditioning retains |P| and loses the signed mod5 covector action.'
   r['remaining_operand']+=' Construct a separately typed phase-retaining matrix/divisor correspondence and original81 state/core map; no unital F5-to-C coefficient map exists.'
   r['next_exact_test']+=' Compare the changed Ad(P) receiver with its forgetful diagonal expectation and an explicitly supplied original81 state/core, retaining the mod5 divisor and field distinction.'
   guards.append('Ad(P) is a changed complex matrix receiver. It is not the mod5 Picard module or a positive original81 state transport; the failed additive diagonal cast does not rule out all geometric positive pullbacks.')
   evidence+=repair
  if n==36:
   r['statement']+=' If unchanged compact equivariance forces zero drift, the prescribed forcing must be a pressure gradient; the declared periodic force(sin(2pi y),0,0) has nonzero curl and fails this condition.'
   r['next_exact_test']+=' Evaluate the actual named force and initial/boundary data against the zero-drift pressure-gradient condition; the displayed nonzero-curl example is a hostile control, not every source force.'
   guards.append('The periodic curl hostile is a declared test force. The original admissible prescribed force, initialized observation and open-strip solution class remain independent obligations.')
   evidence+=repair
  if n==7:
   r['statement']+=' The literal compensated box homotopy has an exact signed singular prism and full inverse-metric bounds1/4..4, but midpoint pullback has a unit jump across the unchanged periodic y seam and fails that H1 domain.'
   r['next_exact_test']+=' Supply a globally seam-compatible original isotopy or declared moving lattice before composing its prism, collars and full tensor with the original native cells and state.'
   guards.append('The local rational singular prism is not an affine native-cell realization or the missing whole recorder isotopy. Moving-box volume transport does not imply fixed-period Sobolev descent.')
   evidence+=prism
  if n in (71,74):
   r['statement']+=' Review quantifies the obstruction: liminf ||[K,U_s^n]||>=||K|| for compactK, and the scalar rank-one cutoff has squared commutator1-(1+n/2)^2/3^n.'
   r['next_exact_test']+=' Measure the finite-cutoff commutator against this lower bound before choosing an approximate-equivariance or changed-trace/state construction.'
  if n==72:
   evidence.append(pin(H/'formal-krylov-qualification-v1.json'))
   guards.append('Lean verifies the generic spanning/commuting linear-map implication only. The four concrete rank81 calculations remain exact computational evidence.')
  if n==32:
   stale='Serre identity uses the now-proved simple sheaf concentration; it is not asserted for arbitrary perfect complexes with negative Ext. Other compatible fullpobjects remain eligible.'
   if stale in guards:guards.remove(stale);removed.append(stale)
   guards.append('The extension uses simple universally gluable perfect objects, so negative Ext vanish by the stated hypothesis. Arbitrary perfect objects with negative Ext and genuinely different kernels remain outside the obstruction.')
  guards=list(dict.fromkeys(guards+[r['remaining_operand']]))
  original=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
  q=dict(schema='Theory401RootSelectedScopedRecord-v1',id=r['id'],ordinal=n,title=r.get('title',r['id'].split('-',1)[-1].replace('-',' ')),campaign='Theory401',lane=lane,integration_lane=lane,record_kind='scoped-result',statement=r['statement'],actual_receiver=r.get('actual_receiver',r.get('actual_changed_receiver')),remaining_operand=r['remaining_operand'],next_exact_test=r['next_exact_test'],guards=guards,parents=prior['parents'],source_action_ordinals=prior.get('source_action_ordinals',[]),test_ordinals=[n],consumes_record_ids=[prior['id']],full_original_record_refs=[original],original_candidate=original,inherited_receiver_description=prior['actual_receiver'],current_receiver_ref=dict(manifest=pin(oldp),json_pointer=f'/records/{n-1}',full_record_preserved=True),evidence=evidence+review_refs+[mp],written_proof=mp,current_guard_adjudication=mp,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,independent_review_depth='Fresh family-specific reconstruction and source review are identified in exact packets; no blanket formal or independent-computation authority is inferred.',automatic_promotions=0,full_parent_closed=False,original_completion_tests_pending=True,native_composable=False,native_input_inferred=False,native_ports=0,semantic_executable=False,callable_services=([{'id':'t401-original-thorin-perpetuity-tail'}]if n==13 else[{'id':'t401-original-cech-frobenius'}]if n==31 else[]),callable_service_admission='Runtime review passed; exact root registry admission is separate from written-result selection.',no_global_formal_proof_inferred=True,status='ADMITTED-SCOPED-WITH-GUARDS',superseded_candidate_guard_text=removed,current_field_qualification=mp,continuity_association_boundary='Historical ordinal or parent association does not itself show applicability; complete literal-receiver routing is independently repaired and root-adjudicated before campaign closure.')
  assert q['actual_receiver'];rows.append(q)
assert len(rows)==75 and {r['ordinal']for r in rows}==set(range(1,76))
rows.sort(key=lambda r:r['ordinal'])
out=dict(schema='Theory401RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,root_decisions=mp,fresh_reviews=list(reviews.values()),records=rows)
p=H/'selected-records-input-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n');print(json.dumps(pin(p)))
