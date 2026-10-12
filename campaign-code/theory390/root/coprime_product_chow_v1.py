import json, hashlib
from pathlib import Path
import sympy as s
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
G=s.diag(3,5); theta=s.Matrix([1,1]); degree=s.Matrix([[3,5]])
P=s.Matrix([[6,-5],[6,-5]]); Q=s.Matrix([[6,10],[-3,-5]])
U=s.Matrix([[2,5],[-1,-3]])
checks={'P_idempotent':P*P==P,'Q_idempotent':Q*Q==Q,'adjoint':G.inv()*Q.T*G==P,'unimodular':U.det()==-1,'Bezout_basis':degree*U==s.Matrix([[1,0]])}
t,u=s.symbols('t u',integer=True)
def proj(t):return theta*s.Matrix([[6+15*t,-5-15*t]])
checks['symbolic_retained_choice']=s.simplify(proj(u)*proj(t)-proj(t))==s.zeros(2)
checks['distinct_choice']=proj(1)!=proj(0)
monoid={3*a+5*b for a in range(31) for b in range(31)}
checks['effective_gaps']=[i for i in range(31) if i not in monoid]==[1,2,4,7]
checks['conductor_induction']=all(i in monoid for i in [8,9,10])
checks['hostile_gcd']=s.gcd(3,6)==3
assert all(checks.values())
def pin(p):
 b=(R/p).read_bytes();return {'path':p,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
proof=pin('campaign-code/theory390/root/coprime-product-chow-proof-v1.md')
out={'schema':'CoprimeProductChowChecks-v1','checks':checks,'status':'PASS','authority':'exact finite algebra checks; actual Chow construction is the separately written proof','proof':proof,'factor_proofs':[pin('campaign-code/theory390/geometry/geometry-derivations-v1.md'),pin('campaign-code/theory389/geometry/CM11-ambient-proof-v1.md')],'automatic_promotions':0}
(D/'coprime-product-chow-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
record={'record_id':'t390-coprime-cm-product-integral-chow-projector','campaign':'Theory390','test_ordinal':69,'parents':['compiler-cm-primitive-field-extension','compiler-global-retained-choice'],'statement':'On the actual F3 product J(y²=x⁷−1)×J(y²=x¹¹−1), Z=2C7−C11 has theta degree1 and Γ=Z×Θ is an integral Chow idempotent with NS image ZΘ. The effective degree monoid is exactly <3,5>; the integral family Z_t retains noncanonical parallel choices.','guards':['Actual F3 product with rational-origin Abel embeddings and product polarization','Signed integral cycles; no effective degree1 cycle','Rank1 is asserted on NS only','Arithmetic Galois equivariance; no unprovided characteristic-zero map','Original CM15 H1 maps and specified benchmark cycle remain absent'],'authority_class':'written-receiver-local-proof-with-independent-review-and-exact-algebra','evidence':[proof,pin('campaign-code/theory390/root/coprime-product-chow-checks-v1.json'),pin('campaign-code/theory390/review-analytic-integral/product-projector-review-v1.md')],'changed_producer_or_guard':'Coprime factor degree ideals combine under an actual product and signed cycle addition, removing the individual integral degree obstruction on this product; effective and tensor receivers remain distinct.','broader_parent_closed':False,'automatic_promotions':0,'successor':'Supply an actual nonproduct morphism or isogeny and compute integral projector transport with degrees, H1 marking and retained t-choice; preserve original CM15 source and target obligations.'}
(D/'coprime-product-chow-record-v1.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print('PASS',len(checks),'exact checks')
