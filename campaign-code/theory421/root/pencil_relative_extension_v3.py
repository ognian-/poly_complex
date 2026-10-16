"""Construct the next actual retained coefficient extension without QQbar composita."""
from sage.all import QQ, QQbar, PolynomialRing, NumberField, sage_eval, ComplexIntervalField
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).resolve().parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
source=ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
cat=json.loads(source.read_text())['generators']; prior=ROOT/'campaign-code/theory420/root/remaining-pencil-relative-output-v2.json'
data=json.loads(prior.read_text());P=PolynomialRing(QQ,'w');w=P.gen();f=P(cat[49]['coefficient_field']['g_polynomial'])
K=NumberField(f,'g',check=False);g=K.gen();T=PolynomialRing(K,'T');t=T.gen()
factors=[T([sage_eval(s,locals={'g':g}) for s in r['coefficients']]) for r in data['relative_factors']]
assert all(r.is_monic() for r in factors)
prod=T(1)
for r in factors:prod*=r
assert prod==T(f)
target=next(r for r,v in zip(factors,data['relative_factors']) if v['retained_roots_not_excluded']==[1])
other=next(r for r,v in zip(factors,data['relative_factors']) if v['retained_roots_not_excluded']==[2])
start=time.monotonic()
print('Exact product checked; constructing six-dimensional quotient over K',flush=True)
L=T.quotient(target,'h');h=L.gen()
assert target.degree()==6 and K.degree()==16
assert L.modulus()==target
assert sum(L(c)*h**i for i,c in enumerate(target.list()))==0
assert sum(L(c)*h**i for i,c in enumerate(f.list()))==0
# Over K(i), the other degree-six polynomial is -target(i*T).
assert target[0]==-other[0] and target[2]==other[2] and target[4]==-other[4]
assert all(target[j]==other[j]==0 for j in [1,3,5])
print('Quotient polynomial identities checked; isolating retained roots',flush=True)
CI=ComplexIntervalField(256)
roots=sorted(f.roots(QQbar,multiplicities=False),key=lambda a:(a.real(),a.imag()))
gball=CI(roots[0]);hball=CI(roots[1]);oball=CI(roots[2])
def value(c):return sum(CI(v)*gball**i for i,v in enumerate(c.list()))
hits=[]
for r in factors:hits.append(sum(value(c)*hball**i for i,c in enumerate(r.list())).contains_zero())
assert hits.count(True)==1 and hits[factors.index(target)]
phase_options=[]
for k in range(4):
    if (oball-CI.gen()**k*hball).contains_zero():phase_options.append(k)
# Exact roots have the same sixfold orbit iff the declared phase matches;
# no assertion is made merely from an interval overlap.
out=dict(schema='Theory421RetainedPencilRelativeExtension-v3',status='EXACT-DEGREE96-RELATIVE-COEFFICIENT-FIELD',
    automatic_promotions=0,receiver_pairs=[[49,65],[54,72],[69,80]],base_degree=16,relative_degree=6,absolute_degree=96,
    polynomial_coefficients=[str(c) for c in target.list()],retained_embedding='g is literal sorted root0; h is literal sorted root1. Exact factor product plus exclusions of every other factor selects this embedding without a full QQbar homomorphism.',
    unique_factor_interval_exclusions=hits,root2_phase_candidates=phase_options,
    exact_opposite_factor_relation='other(T)=-target(i*T), i^2=-1; a retained root still needs its matching phase.',
    representation='Explicit rank-six polynomial quotient over the degree16 field; irreducibility is the previously computed exact factorization input. No absolute-field normalization is required.',
    source_execution='Consumes the previously source-verified Kummer factorization as an exact input and constructs its actual next extension; no generic monodromy theorem imported.',
    elapsed_seconds=time.monotonic()-start,
    remaining=['Adjoin the marked principal cube roots c=(g^2)^(1/3) and the required cyclotomic constants.',
        'Compute the original conic subresultants and verify retained embeddings before claiming new I2 intersections.',
        'No generic Jacobian, torsor equation or new fiber type follows from this coefficient extension.'])
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out['inputs']=[pin(source),pin(prior),pin(Path(__file__))]
path=D/'pencil-relative-extension-output-v3.json';assert not path.exists();path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k]for k in ['status','absolute_degree','root2_phase_candidates','elapsed_seconds']}))
