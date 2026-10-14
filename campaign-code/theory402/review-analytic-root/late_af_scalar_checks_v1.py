"""Late ordered-group producer on its actual scalar probability receiver."""
from pathlib import Path
from itertools import product
import json
from sage.all import QQ, vector, RealIntervalField

D=Path(__file__).parent;R=RealIntervalField(180)
alphabet=(1,-1,2,-2)
delta=QQ(3)/11
def words(n):
    ws=[()]
    for j in range(n):ws=[w+(x,)for w in ws for x in alphabet if not w or x!=-w[-1]]
    return ws
def psi(w,j):
    choices=[x for x in alphabet if x!=-w[j-2]]
    return [1,-1,0][choices.index(w[j-1])]
def expect(ws,f,n):
    sums={};counts={}
    for w,x in zip(ws,f):
        key=w[:n];sums[key]=sums.get(key,0)+x;counts[key]=counts.get(key,0)+1
    return vector(QQ,[sums[w[:n]]/counts[w[:n]]for w in ws])
def enc(x):return [str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for N in [3,5,6]:
    ws=words(N);d=len(ws)
    ps=[vector(QQ,[psi(w,j)for w in ws])for j in range(2,N+1)]
    assert all(sum(p)==0 and p.dot_product(p)/d==QQ(2)/3 for p in ps)
    assert all(ps[i].dot_product(ps[j])==0 for i in range(len(ps))for j in range(i))
    f=vector(QQ,[1]*d)+sum((QQ(1)/(4*2**j)*ps[j-2]for j in range(2,N+1)),vector(QQ,[0]*d))
    assert min(f)>QQ(3)/4 and max(f)<QQ(5)/4 and sum(f)==d
    T=lambda v:(1-delta)*v+delta*sum(v)/d*vector(QQ,[1]*d)
    tf=T(f)
    E=[expect(ws,f,n)for n in range(N+1)]
    assert all(expect(ws,tf,n)==T(E[n])for n in range(N+1))
    energy=sum(QQ(16)**j*(f-expect(ws,f,j-1)).dot_product(f-expect(ws,f,j-1))/d
        - QQ(16)**j*(f-expect(ws,f,j)).dot_product(f-expect(ws,f,j))/d for j in range(1,N+1))
    expected=sum(QQ(16)**j*QQ(2)/3/(16*4**j) for j in range(2,N+1))
    assert energy==expected
    transformed_energy=(1-delta)**2*energy
    entropy=sum(R(x)*R(x).log()for x in f)/d
    transformed_entropy=sum(R(x)*R(x).log()for x in tf)/d
    assert transformed_entropy.upper()<((1-delta)*entropy).lower()
    # Weighted Jeffreys form and its fixed density-range lower bound.
    production=R(0);after=R(0)
    for n in range(N):
        en=E[n];ten=T(en);weight=QQ(16)**(n+1)-(QQ(16)**n if n else 0)
        J=sum((R(x)-R(y))*(R(x).log()-R(y).log())for x,y in zip(f,en))/d
        TJ=sum((R(x)-R(y))*(R(x).log()-R(y).log())for x,y in zip(tf,ten))/d
        production+=weight*J;after+=weight*TJ
    assert production.lower()>QQ(4)/5*energy
    assert after.lower()>QQ(4)/5*transformed_energy
    assert after.upper()<((1-delta)*production).lower()
    rows.append(dict(depth=N,cylinders=d,delta=str(delta),density_range=[str(min(f)),str(max(f))],
      martingale_norm_squared='2/3',pairwise_orthogonal=True,all_refinement_squares=True,
      entropy=enc(entropy),reset_entropy=enc(transformed_entropy),energy=str(energy),
      reset_energy=str(transformed_energy),Jeffreys_production=enc(production),
      reset_Jeffreys_production=enc(after)))
out=dict(schema='Theory402LateAFScalarResetChecks-v1',automatic_promotions=0,
    actual_carrier='Uniform reduced-word F2 boundary with four first branches and three subsequent branches',
    source_producer='root/simple-af-order-bridge-output-v1.json; this extension acts on the original scalar cylinder algebra, not the target simple AF algebra',
    finite_checks=rows,
    all_level_result='rho_delta commutes with E_n, D_n, and every supplied closed hierarchical scalar generator by spectral summability; it preserves constants and nu.',
    entropy_result='D(rho_delta f||1)<=(1-delta)D(f||1); each conditional Jeffreys term contracts by at most1-delta.',
    geometric_rate_hostile='For rates16^n and f=1+(1/4)sum_{n>=2}2^-n psi_n, bounded faithful f has finite entropy but infinite energy and weighted Jeffreys production. The reset scales detail by1-delta and preserves that divergence.',
    general_unbounded_rate_hostile='For any supplied increasing unbounded rates r_n, select increasing levels j_k>=2 with r_(j_k)>=16^k and use f=1+(1/4)sum_{k>=1}2^-k psi_(j_k). Orthogonality and the density-range log slope lower bound force infinite production before and after the reset.',
    rate_guard='The concrete finite executions use16^n, not substituted original Gamma rates. The sparse all-rate argument requires and explicitly uses unboundedness of the supplied actual rate sequence.',
    norm_equivariance_guard='[rho_delta,U_g]=delta[E0,U_g]; the identity component makes rho_delta noncompact for0<delta<1. This does not repair compact/cylinder-cutoff equivariance.',
    source_AF_guard='No chosen *-homomorphism, equivariant AF intertwining limit, original noncommutative PF core, or state/clock identification is supplied.',
    native_ports=0,whole_parent_closed=False)
p=D/'late-af-scalar-output-v1.json';assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS3 reset/refinement, entropy, energy and weighted-Jeffreys examples; unbounded-rate hostile proved separately')
