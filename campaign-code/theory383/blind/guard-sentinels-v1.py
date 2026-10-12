"""Small exact hostiles for the prospectively frozen benchmark guards.

These are receiver-independent falsifiers of forbidden implications, not
benchmark solutions or replays of an inherited mathematical service.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
import hashlib, json

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
def pin(p):
    b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

negative_degree=Q(-1)
assert negative_degree<0
effective_degrees=[sum(Q(a) for a in multiplicities)
    for multiplicities in [(0,0),(1,0),(0,1),(1,2)]]
assert all(d>=0 for d in effective_degrees)
hessians=[[[Q(1),q],[q,Q(1)]] for q in [Q(0),Q(1,2)]]
minors=[(h[0][0],h[0][0]*h[1][1]-h[0][1]*h[1][0]) for h in hessians]
assert all(a>0 and b>0 for a,b in minors)
assert [h[0][0] for h in hessians]==[Q(1),Q(1)]
assert hessians[0][0][1]!=hessians[1][0][1]
groups=[list(range(n)) for n in [1,2]]
orbits=[[[0]] for _ in groups]
stabilizers=[[g for g in group if 0==0] for group in groups]
assert orbits[0]==orbits[1] and list(map(len,stabilizers))==[1,2]
denominator_hostiles=[]
for D in range(1,65):
    n=D+1
    value=Q(D,factorial(n))
    assert value.denominator>1
    denominator_hostiles.append(dict(candidate_common_denominator=D,index=n,
        denominator_after_multiplication=value.denominator))
frozen=json.loads((OUT/'prospective-questions-v1.json').read_text())
gates=[]
for c in frozen['clients']:
    spec=json.loads((ROOT/c['spec']['path']).read_text())
    assert pin(ROOT/c['spec']['path'])==c['spec']
    assert spec['hard_obligations']==c['obligations']
    gates.extend(dict(client_id=c['client_id'],obligation_id=o['id'],status='open',
        expected_type=o['expected_type'],discharge_test=o['discharge_test']) for o in c['obligations'])
assert len(gates)==15
receipt=dict(schema='Theory383BlindGuardSentinels-v1',automatic_promotions=0,
    authority='exact rational/finite controls plus elementary written arguments; advisory, not standing-gate discharge',
    guards=[
        dict(client_id='classical-hodge',status='guard-preserved',
            exact_witness='The rational zero-cycle -[p] on P1 has degree -1.',
            argument='Every effective rational zero-cycle has nonnegative degree, since each coefficient and each closed-point degree is nonnegative. Thus algebraic cycle-class existence alone does not supply effectivity. This does not obstruct positive effective classes or the general rational Hodge question.',
            checked_values=dict(negative_cycle_degree=str(negative_degree),sample_effective_degrees=list(map(str,effective_degrees)))),
        dict(client_id='categorical-kahler',status='guard-preserved',
            exact_witness='F0=(x^2+y^2)/2 and F1=(x^2+y^2+xy)/2 have identical Hessian diagonals and positive definite Hessians; mixed derivatives are 0 and 1/2.',
            argument='Sylvester principal minors are (1,1) and (1,3/4). Diagonal response and positivity therefore do not determine mixed response. No Kähler geometry or native arrow is inferred from this Hessian control.',
            checked_values=dict(principal_minors=[[str(a),str(b)] for a,b in minors],off_diagonal=['0','1/2'])),
        dict(client_id='discrete-lie',status='guard-preserved',
            exact_witness='The trivial group and C2 acting trivially on one point have identical one-point orbit sets but stabilizer orders 1 and 2.',
            argument='An equivalence of the two action groupoids would induce an isomorphism of automorphism groups, impossible for these orders. Quotient coincidence cannot establish action-groupoid equivalence or erase stabilizers.',
            checked_values=dict(orbit_counts=[1,1],stabilizer_orders=[1,2])),
        dict(client_id='condensed-perfectoid',status='guard-preserved',
            exact_witness='The sequence (1/n!) in product_n Q has no common nonzero integer denominator.',
            argument='Every element of Q tensor_Z product_n Z is a finite sum of rational multiples of integral sequences, hence has a common integer denominator D. For n>D, n!>D, so D/n! is nonintegral. Thus ordinary algebraic tensor does not commute with this infinite product. The result is only this ordinary tensor comparison; it neither refutes finite-perfect solid exchange nor supplies perfectoid descent.',
            checked_values=dict(denominator_candidates_tested=64,finite_checks=denominator_hostiles)),
    ],standing_gates=gates,hard_gates_open=15,hard_discharges=0,
    native_Source_instances=0,mathematical_service_executions=0)
with (OUT/'guard-sentinels-v1.json').open('x') as f:
    json.dump(receipt,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(dict(guards=4,hard_gates_open=15,hard_discharges=0,receipt=pin(OUT/'guard-sentinels-v1.json')),indent=2))
