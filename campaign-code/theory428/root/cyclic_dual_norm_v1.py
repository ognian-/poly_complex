"""Exact changed-degree/arity tests of the cohomological norm mechanism."""
from sage.all import *
from pathlib import Path
import json

D=Path(__file__).resolve().parent
def one(d,r):
    # Row basis a_i=e_i-e_(d-1) of the homological augmentation ideal.
    g=matrix(ZZ,d-1,d-1)
    for i in range(d-1):
        if i+1<d-1:g[i,i+1]+=1
        g[i,0]-=1
    assert g**d==identity_matrix(ZZ,d-1)
    # Dual row-coordinate representation: inverse transpose, explicitly.
    dual=matrix(ZZ,g.inverse().T)
    G=identity_matrix(ZZ,1)
    for _ in range(r):G=G.tensor_product(dual)
    n=G.nrows();I=identity_matrix(ZZ,n)
    assert G**d==I
    N=sum((G**i for i in range(d)),zero_matrix(ZZ,n))
    K=(G-I).left_kernel().basis_matrix()
    assert N*(G-I)==0
    cols=K.pivots()
    C=N.matrix_from_columns(cols)*K.matrix_from_columns(cols).inverse()
    assert C*K==N and all(x in ZZ for x in C.list())
    C=matrix(ZZ,C)
    factors=[abs(int(x))for x in C.smith_form(transformation=False).diagonal()if x]
    assert len(factors)==K.nrows()
    torsion=[x for x in factors if x!=1]
    expected=[d] if r%2==0 else []
    assert torsion==expected,(d,r,torsion)
    return dict(degree=d,dual_tensor_arity=r,ambient_rank=n,invariant_rank=int(K.nrows()),
        norm_cokernel_invariant_factors=torsion,norm_index=int(prod(factors)),
        dual_variance_explicit=True,unnormalized_norm=True,
        written_shift='TateH^0((Idual)^r)=TateH^r(Z)')

rows=[one(d,r)for d,r in [(2,2),(2,4),(2,6),(3,2),(3,4),(3,6),(4,2),(4,3),(4,4),(8,2),(3,3),(3,5)]]
out=dict(schema='Theory428CohomologicalNormParityChecks-v1',status='PASS-PENDING-REVIEW',
 checks=rows,actual_octic_defect=dict(degree=8,cohomological_steps=6,cyclic_cokernel=8,
    authority='Written actual-cover Tate/Cartan-Leray/Gysin proof; not a computed117649-square tensor matrix'),
 changed_parity_rejects_same_cokernel=True,automatic_promotions=0,root_adjudicated=False,
 nonclaims=['No original24/Pham basis, integral fourfold monodromy Smith form or algebraic-cycle equations.'])
(D/'cyclic-dual-norm-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
