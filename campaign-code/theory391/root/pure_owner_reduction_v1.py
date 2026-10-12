"""Use the forced owner face BEFORE an exact new minimization.

This instance solver certifies a reduced unconstrained optimum only when its
remaining law entries are nonnegative. Otherwise more cone work is required.
"""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix,vector
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory389/root'))
from chain_composition_service_v1 import execute as raw_solve
OUT=Path(__file__).with_name('experiments')
def run(name):
    z=json.load(open(OUT/(name+'-input-v1.json')))
    raw=raw_solve(dict(z,schema='ChainCompositionCorrectionInput-v1'))
    p=matrix(QQ,z['projection']);T=matrix(QQ,z['feasible_section']);G=matrix(QQ,z['metric'])
    W=matrix(QQ,raw['kernel_basis']);N=matrix(QQ,raw['homogeneous_coordinate_basis'])
    n,m=T.dimensions();r=raw['tangent_dimension'];Es=[]
    for a,j in raw['graded_variables']:
        E=matrix(QQ,n,m);E.set_column(j,W.column(a));Es.append(E)
    Zs=[sum((c*E for c,E in zip(col,Es)),matrix(QQ,n,m)) for col in N.columns()]
    H=matrix(QQ,raw['tangent_gram']);b=vector(QQ,raw['tangent_pairings'])
    forced=[(i,j) for i in range(n) for j in range(m) if z['degrees'][i]==z['small_degrees'][j]==0 and p[j,i]!=1]
    F=matrix(QQ,len(forced),r,lambda a,j:Zs[j][forced[a]])
    rhs=vector(QQ,[-T[i,j] for i,j in forced]);x0=F.solve_right(rhs)
    K=F.right_kernel().basis_matrix().transpose()
    Hr=K.transpose()*H*K;br=K.transpose()*(H*x0+b)
    y=-Hr.solve_right(br) if K.ncols() else vector(QQ,[]);x=x0+K*y
    S=T+sum((c*Z for c,Z in zip(x,Zs)),matrix(QQ,n,m))
    assert all(S[i,j]>=0 for i in range(n) for j in range(m) if z['degrees'][i]==z['small_degrees'][j]==0),'Reduced face optimum needs a further cone solve'
    assert p*S==matrix.identity(QQ,m)
    assert matrix(QQ,z['boundary'])*S==S*matrix(QQ,z['small_boundary'])
    assert K.transpose()*(H*x+b)==0
    # Only now compare to independently saved full-cone result.
    prior=json.load(open(OUT/(name+'-output-v1.json')))
    assert S==matrix(QQ,prior['optimal_section'])
    return dict(case=name,original_tangent=r,forced_entries=len(forced),forced_constraint_rank=int(F.rank()),reduced_tangent=K.ncols(),
        residual_gradient_zero=True,remaining_positivity_checked=True,full_cone_optimum_independently_reconstructed=True,
        metric='Exact restriction of the original quotient-weighted metric, not a coordinate Euclidean replacement.')
def main():
    rows=[run(name) for name in ['positive-a','positive-b','positive-c','positive-ba','positive-ac','positive-bac']]
    x=dict(schema='Theory391PureOwnerReducedSolve-v1',automatic_promotions=0,rows=rows,
        numerical_optimization_used=False,guard='Remaining positivity must be checked; pure-owner support alone does not solve every cone problem.')
    (OUT/'pure-owner-reduced-solve-v1.json').write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');print(json.dumps(rows))
if __name__=='__main__':main()
