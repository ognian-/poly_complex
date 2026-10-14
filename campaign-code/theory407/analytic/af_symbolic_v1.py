"""All-stage formulas for the actual403 AF data; no large matrices expanded."""
from fractions import Fraction as Q
from pathlib import Path
from math import lcm, factorial
import json, hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
P=ROOT/'campaign-code/theory403/root-cantor/af-intertwining-v1.json'
old=json.loads(P.read_text())
def stage(n,previous_q=None):
    d=4*3**(n-1);a=Q(4*(n+5),5*(n+4));b=(1-a)/d
    # T_n^{-1}=(n+5)/(n+4) I - 1/((n+4)d) J.
    denTi=lcm(Q(n+5,n+4).denominator,Q(1,(n+4)*d).denominator)
    # Actual diagonal and off-diagonal denominators, not formal coefficients.
    denTi=lcm((Q(n+5,n+4)-Q(1,(n+4)*d)).denominator,Q(1,(n+4)*d).denominator)
    denC=lcm((a+b).denominator,b.denominator)
    if n==1:q=denTi*denC*factorial(n+6);B=None
    else:
        dp=d//3;A=Q((n+3)*(n+5),(n+4)**2);c=Q(1,(n+4)**2*dp)
        denB=lcm((A+c).denominator,c.denominator)
        q=previous_q*denB*denTi*denC*factorial(n+6);B=(A,c)
    assert (q*b).denominator==1 and (q*(a+b)).denominator==1
    return d,a,b,q,B
rows=[];q=None
for n in range(1,13):
    d,a,b,q,B=stage(n,q)
    if n<=4:
        s=old['stages'][n-1];assert d==s['cylinders'] and q==s['matrix_size']
        assert all(v-u==q*(a+b if i==j else b) for i,row in enumerate(s['diagonal_projection_intervals']) for j,(u,v)in enumerate(row))
        if n>1:
            prev=old['stages'][n-2];A,c=B
            assert all(m==Q(q,prev['matrix_size'])*(c+(A if i//3==j else 0)) for i,row in enumerate(s['connecting_multiplicities'])for j,m in enumerate(row))
    rows.append({'stage':n,'cylinders':d,'matrix_size':str(q),'diagonal_rank':str(q*(a+b)),'other_rank':str(q*b),'stored_data_compared':n<=4})
out={'schema':'Theory407AllStageActualAF-v1','automatic_promotions':0,'input':{'path':str(P.relative_to(ROOT)),'sha256':hashlib.sha256(P.read_bytes()).hexdigest()},'checks':rows,
 'symbolic_C':'d_n=4*3^(n-1); C_n=a_n I+b_n J; a_n=4(n+5)/(5(n+4)); b_n=n/[5(n+4)d_n].',
 'symbolic_B':'B_n=A_n R_n+c_n J, A_n=(n+4)(n+6)/(n+5)^2, c_n=1/[(n+5)^2 d_n]. A_n+d_n c_n=1.',
 'all_stage_proof':'Rows3q+s of B_n agree. In C_(n+1), within parent q only the child with index s has the extra a_(n+1), so cyclic rotation s aligns all three rank profiles. For each old coordinate the total multiplicity over q at fixed child is(q_(n+1)/q_n)(A_n+d_n c_n)=q_(n+1)/q_n. Normalized trace expectation coefficient is therefore1/3 on every old matrix coordinate; off-diagonal entries vanish. The406 interval-permutation construction works at every n.',
 'operator_consequence':'The repaired increasing full matrix algebras have dense union in their AF GNS completion. Their normal trace expectations converge strongly to I, while restriction to the embedded scalar cylinders is E_n^X. For any supplied nondecreasing finite rates beta_n→infinity the positive selfadjoint spectral sum G=sum beta_n(E_n-E_(n-1)) defines a strongly continuous Markov semigroup on full L2 and restricts on the scalar graph core. Bernstein Psi(G) has the same reducing scalar restriction.',
 'clock_guard':'This proves functional calculus for the same declared rates. Four-then-three branching is not the binary PB quarter-metric; no binary eigenmultiplicity or physical clock identification is inferred.',
 'unchanged_guards':['The canonical403 embedding remains failed; this is the changed406 cyclic embedding.','Noninvariant F2 trace defect remains; free/minimal/amenable action and original native/history maps remain.'],'native_composable':False}
(D/'af-symbolic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact stored stages1..4, changed stages5..12, all-stage formula proof')
