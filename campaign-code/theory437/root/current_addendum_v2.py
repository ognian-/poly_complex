"""Append current qualifications; preserve all version-one publication bytes."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3]
P='campaign-code/theory437/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x,raw=False):
 b=x.encode() if raw else (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode()
 f=R/p;assert not f.exists() or f.read_bytes()==b,p
 f.write_bytes(b);return pin(p)
proof=pin(P+'k3-successor/involution-derivation-v1.md')
review=pin(P+'review-math/successor-review-v1.json')
probe=pin(P+'root/curved/successor-probe-v1.json')
decision=put(P+'root/current-addendum-v2.json',dict(schema='Theory437CurrentAddendum-v2',adjudicated_by='root',root_adjudicated=True,
 previous_publication=pin('theory437-scoped-math-publication-v1.json'),independent_review=review,
 decisions=['Clarify that the four sheets lying in V1 concern the actual moving alpha=phi−2, not arbitrary central CM inputs.',
 'Admit the explicit symplectic involution and its invariant-field equation on Q for all smooth a. Its quotient has not yet been identified with a Kummer or the particular Morrison target.',
 'Admit Smith8/16 and denominator16 within the two named rational-class lattices only. Central sheet averaging sums to zero; no arithmetic descent conclusion is inferred.',
 'Preserve the intentional inherited native policy failure, and register a versioned migration obligation. No policy bypass or successful native execution claim.'],
 evidence=[proof,probe,review,pin(P+'review-runtime/native-policy-role-review-v1.json')],
 new_written_records=0,new_services=0,new_native_rules=0,automatic_promotions=0))
old=read(P+'root/receiver-overlay-v1.json')
ids={'t437-curved-exact-original-marking','t436-curved-explicit-cycle-basis-V1','t437-curved-marked-plane-equation-inverse','t437-k3-quotient-side-Kummer-existence'}
rows=[]
for source in old['qualifications']:
 if source['record_id'] not in ids:continue
 q=copy.deepcopy(source)
 q['evidence'] += [decision,review]
 q['current_statement']=q['current_statement'].replace('All four common sheets are explicit and consistent with V1.','All four common sheets of the actual moving alpha=phi−2 are explicit and lie in V1.')
 if q['record_id']=='t437-curved-marked-plane-equation-inverse':
  q['current_statement'] += ' Within the two named lattices of rational classes, the cycle-pair coefficient matrix has Smith factors8,16 and index128. Each basis target has unique pair coefficients with denominator16; this is not ambient Betti saturation.'
  q['evidence'].append(probe)
 if q['record_id']=='t437-k3-quotient-side-Kummer-existence':
  q['current_statement'] += ' A further exact pass constructs iota(r,x,y)=(a²/r,a⁴x/r⁴,−a⁶y/r⁶), an actual symplectic involution of Q with eight fixed points. Its degree-two quotient has invariant equation v²=(u²−4a²)(X³−(u−1−a²)²). Its specific Kummer identification remains unproved.'
  q['current_remaining_operand']='Identify the explicit quotient as the promised abelian Kummer, or distinguish it; construct abelian equations, degree-three donor gluing, integral marking and field descent. Rank-jump extensions remain separate.'
  q['retained_residual']=q['current_remaining_operand']
  q['current_next_exact_test']='Use d=u²−4a², xprime=dX, yprime=dv to obtain the Weierstrass model. Check the candidate I0*,I0*,IV,IV* fibres, torsion-height bound, integral quotient index and Kummer criterion before identifying the target.'
  q['current_guards'] += ['The explicit involution and invariant-field equation require only a≠0,±1. The rank-four lattice and abelian-existence statements still require nonisogeny.',
   'A symplectic involution alone does not prove its target is the particular Shioda–Inose Kummer.']
  q['evidence'] += [proof,pin(P+'k3-successor/symbolic-receipt-v1.json'),pin(P+'review-math/successor-route-advisory-v1.md')]
 rows.append(q)
overlay=put(P+'root/receiver-overlay-v2.json',dict(schema='ReviewedRecordQualificationOverlay-v1',adjudicated_by='root',root_adjudicated=True,
 qualifications=rows,replaces_record_ids=sorted(ids),automatic_promotions=0))
config=read('theory437-search-current-v1.json')
config.update(documentation_revision='theory437-v2',immutable_configuration='theory437-search-current-v2.json',
 immutable_manual='theory437-search-manual-v2.md',manual='theory437-search-manual-v2.md',
 previous_documentation_configuration=pin('theory437-search-current-v1.json'),current_qualification_addendum=decision)
config['reviewed_frontier']['qualification_overlays'].append(overlay)
config['known_runtime_limitations']=[dict(route='apoly/current_atlas_search_417.py and policy-bound native preparation',
 status='inherited current-policy pin rejection; no native execution claim',evidence=pin(P+'review-runtime/native-policy-role-review-v1.json'),
 obligation='search-native-policy-migration-437',guard='Preserve live policy and old evidence; versioned reviewed readmission required. The435 reviewed and checked-service routes remain separately usable.')]
config['policy_bound_native_search']['prepare']=config['policy_bound_native_search']['prepare'].replace('theory437-search-current-v1.json','theory437-search-current-v2.json')
put('theory437-search-current-v2.json',config)
manual=(R/'theory437-search-manual-v1.md').read_text().replace('theory437-search-current-v1.json','theory437-search-current-v2.json')
manual=manual.replace('Native417 routing, policy-bound preparation, corpus retrieval and historical\nchecked-service contracts remain inherited.',
 'Native417 declarations remain inherited, but direct native execution and policy-bound preparation currently fail their intentional current-policy pin check. This failure also occurs under the436 baseline. The migration obligation is `search-native-policy-migration-437`; do not substitute historical policy or claim a successful native route. Corpus retrieval and historical checked-service contracts remain inherited.')
manual=manual.replace('Written proofs, exact computational checks and pending questions retain distinct',
 'The current compact addendum also records the exact quotient-side symplectic involution and its invariant equation, while retaining the unproved Kummer identification. The four moving sheets lying in V1 refer specifically to alpha=phi−2.\n\nWritten proofs, exact computational checks and pending questions retain distinct')
put('theory437-search-manual-v2.md',manual,True)
print('Version2 written: four current qualifications, explicit native limitation; no aliases activated.')
