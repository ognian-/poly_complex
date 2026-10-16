from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
K=CyclotomicField(3);z=K.gen()
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
a=read('campaign-code/theory421/root/ns-order-three-output-v1.json');b=read(str((D/'ns-order-three-reconstruction-v2.json').relative_to(ROOT)))
parse=lambda x:K(sage_eval(x,locals={'zeta3':z}))
A=matrix(K,[[parse(v)for v in c]for c in a['action_columns']]).transpose();B=matrix(K,[[parse(v)for v in r]for r in b['holomorphic_action_matrix']]);assert A==B
I=identity_matrix(K,25);P=[(I+z**(-i)*A+z**(-2*i)*A**2)/3 for i in range(3)]
assert sum(P)==I and [p.rank()for p in P]==[7,10,8]
assert all(P[i]*P[j]==(P[i]if i==j else 0)for i in range(3)for j in range(3))
V=matrix(K,[[parse(v)for v in r]for r in a['invariant_forms']]);assert V.rank()==7 and all(A*v==v for v in V.rows())
for r in a['compact_cyclic_quotients']:
 g,f,q=r['source_genus'],r['fixed_points'],r['quotient_genus'];assert 2*g-2==3*(2*q-2)+2*f;assert r['faithful_H1_rank_each']==2*q+f-2
assert a['top_h_odd_invariant_holomorphic_dimension']==13-7==6
source=ROOT.parent/'openai/math/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026/build/paper.tex';span='\n'.join(source.read_text().splitlines()[659:719])
assert 'inverse pullbacks' in span and '2g+r-2' in span
out=dict(schema='Theory421IndependentNSAddendumReview-v1',status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,root_inputs=[pin('campaign-code/theory421/root/'+n)for n in ['ns_order_three_v1.py','ns-order-three-output-v1.json','ns-order-three-derivation-v1.md','ns-order-three-followup-question-v1.json','source-read-v1.json']],independent_precomparison_calculation=pin(D/'ns-reconstruction-freeze-v1.json'),source=pin(source),source_span=dict(lines=[660,719],sha256=sha256(span.encode()).hexdigest()),exact_checks=['Root25x25 actual action equals independently derived matrix entry by entry','All three projectors orthogonal and ranks7,10,8','Seven actual invariant forms independently fixed and independent','All three RH and faithful cyclic rank identities','Direct/inverse source character labels explicitly distinguished'],mathematical_review=['The map on E permutes the three u_j with the correct j+2 shift, preserves the retained radical product, and fixes the actual square radicands r^2 and h^2=r/y; hence it defines an order-three automorphism of the connected field and its smooth projective normalization.','At each of the three p=0 base points the unique cyclically fixed retained t-sign triple is(2,2,2). The unramified quadratic fibers give respectively3,6,12 fixed points. There are no others because a fixed point maps to a fixed point on E, whose infinity points are permuted.','The four V4 conjugate sums y are generically distinct; equality forces u_i=u_j. Thus the displayed quartic is the minimal polynomial over E and C(s), and degree comparison identifies the actual fixed field C(s,y). The independently nontrivial r and h quadratic extensions identify the successive fixed fields C(s,y,r) and C(s,y,r,h).','Smooth quotient genera4,7,13 follow from RH. Their nontrivial faithful H1 ranks9,18,36 use only the exact rank/Hodge-idempotent source mechanism.','The commuting h involution decomposes the13-dimensional invariant holomorphic space into its7-dimensional even part and6-dimensional odd part. This proves a dimension and geometric target, not an explicit odd basis.'],remaining=['Explicit six top odd invariant forms and all24 h-odd forms','Actual98-cycle action/period/cup comparison and original Work2/K3/octic transports','Integral character gluing, marked polarization and arithmetic Q8 comparison'],authority='Independent exact reconstruction plus compact function-field review. Root admission required; no general Hodge or CM-supply theorem imported.')
(D/'ns-addendum-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS independent NS addendum review; actual quotient genera4,7,13')
