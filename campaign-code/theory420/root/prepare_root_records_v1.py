"""Five bounded root research candidates; no authoritative atlas mutation."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
def rd(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
prior=rd('campaign-code/theory419/root/proposed-records-v2.json')['records']
tests=rd('campaign-code/theory419/root/successor-test-portfolio-v1.json')['tests']
octfiles=['octic-gram-marking-output-v1.json','octic-phase-reduction-output-v1.json','octic-gram-marking-derivation-v1.md']
nsfiles=['ns-radical-tower-output-v1.json','ns-radical-marking-output-v1.json','ns-radical-tower-derivation-v1.md','ns-torsion-divisors-output-v1.json','ns-torsion-divisors-derivation-v1.md']
octic='The two actual non-CI octic equation classes have Gram12288I2. Exact geometric Fermat differential norms, graph cup products and degree64 transfer give M^tM=128I2 against the marked V1 basis. Actual cycle denominators are powers of2, and the retained rho_q action forces M=8[[epsilon,-eta],[eta,epsilon]], epsilon,eta in{+1,-1}. Thus only four retained sign alternatives remain; after selecting the two signs the prescribed class coefficients are exactly+/-1/16. No sign is selected by the norm computation.'
ns='The actual retained NS quotient tower now has explicit radical curve equations over E:p^3-s^3=2: t_j^2=(s^4/a)(zeta^j*p^2-s^2), t0*t1*t2=-2L, y=sum(t_j), r^2=a, h^2=r/y. Exact inverse formulas and compact valuation rank3 give genera1/5/13/25/49. All144 certified labels match the prior subgroup choices, so these are the same Prym receivers. The two etale pullback kernels have explicit degree-zero divisor representatives and trivializations r,h, rather than only abstract F2 coordinates.'
debt_oct='Determine the signs of the two actual intersections (C0,A)=256epsilon and (C0,B)=256eta, preserving the original branches/orientation. Retain original24 integral/Pham comparison, special-fiber extension, unrestricted total/strict Chow gluing, and arbitrary-input reconstruction/precision bounds.'
debt_ns='Construct projective Prym/Jacobian equations, full addition-kernel torsion ideals and period matrices; complete the original14-coefficient component ideal,174/312 scalar transitions and Chow descent, transcendental4 and original18/84/134 geometric cochain/cup/deRham/ordered-place comparisons. Actual curve-field and Pic0 divisor constructions do not provide those original maps.'
rows=[]
for old in prior:
 n=old['ordinal'];r={**old};t=tests[n-1]
 r.update(schema='Theory420RootScopedCandidate-v1',id=f't420-{old["lane"]}-{n}',actual_receiver=t['actual_receiver'],
          full_current_test=ref('campaign-code/theory419/root/successor-test-portfolio-v1.json',f'/tests/{n-1}'),
          completed_inputs=ref('campaign-code/theory419/root/selected-records-input-v1.json',f'/records/{n-1}'),
          consumes_record_ids=[f't419-{old["lane"]}-{n}'],root_adjudicated=False,automatic_promotions=0,
          full_parent_closed=False,full_original_predicate_closed=False,
          guards=['Candidate pending independent review and root adjudication.','Original coefficient, branch, marking, orientation, domain, grading, variance and effectivity guards remain.','No native composition, formal proof or whole-parent closure follows from these written and exact computational candidates.','Four octic marking alternatives remain distinct; no unsigned Gram is an oriented comparison.','Explicit normalized curve equations are not projective Prym equations or original K3/Work2 marking.'])
 if n in [77,79]:
  r.update(statement=octic,construction=octic,family_ids=['actual-octic-fermat-cup','dyadic-finite-marking'],remaining_operand=debt_oct,next_exact_test=debt_oct,evidence=[pin(D/p)for p in octfiles]+[pin('campaign-code/theory420/analytic/fermat-hodge-weights-v1.json')])
 else:
  statement=ns if n==89 else ns+' '+('The current cellular/bar and polarized-quotient donors remain distinct from the original134 receiver; their actual peer comparisons are preserved separately.'if n==83 else octic+' The remaining fixed-pencil pair calculations now receive an explicit relative-field factorization probe instead of an implicit QQbar compositum; no new I2 type is claimed before exact intersections.')
  r.update(statement=statement,construction=statement,family_ids=['actual-NS-radical-tower','actual-NS-etale-divisors']+(['dyadic-finite-marking','remaining-pencil-relative-field']if n==88 else []),remaining_operand=debt_ns+(' '+debt_oct if n==88 else ''),evidence=[pin(D/p)for p in nsfiles]+([pin(D/p)for p in octfiles]if n==88 else []))
  r['next_exact_test']=r['remaining_operand']
  r['source_ids']=sorted(set(r.get('source_ids',[])+['fonollosa-2609.33491-Kummer-valuation-marking','2609.17703v1-prym-polarization']))
 rows.append(r)
out=dict(schema='Theory420RootCandidates-v1',records=rows,automatic_promotions=0,authority='Advisory only; root final admission follows independent mathematical review.',
          original_full_obligations_preserved=True)
(D/'proposed-records-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(records=len(rows),ordinals=[r['ordinal']for r in rows])))
