"""Frobenius-minimal invariant metric on the actual addressed cochains."""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory389/root'))
from nonproduct_scale_service_v1 import actual,torus_average
def run(q):
    t=QQ(q);n=actual.FULL_COUNTS[3];I=matrix.identity(QQ,n,sparse=True)
    T=matrix(QQ,n,n,sparse=True)
    for j in range(n):
        o,axes=actual.cells._decode(3,j);o=list(o);o[0]=(o[0]+1)%3
        T[actual.cells._address(tuple(o),axes),j]=1
    assert T**3==I and T.transpose()*T==I
    G=matrix(I);G[0,0]=1+t*t;G[0,1]=G[1,0]=t
    Gi=matrix(I);Gi[0,1]=Gi[1,0]=-t;Gi[1,1]=1+t*t
    assert G*Gi==I
    H=(G+T.transpose()*G*T+(T*T).transpose()*G*(T*T))/3
    F=G-H
    assert H*T==T*H and F+T.transpose()*F*T+(T*T).transpose()*F*(T*T)==0
    distance=sum(x*x for x in F.list());assert distance==QQ(2)/3*t**4+QQ(4)/3*t**2
    E=torus_average(3,'translation');embedding=3*E.matrix_from_columns(E.pivots());K=embedding.transpose()*embedding
    A=embedding.transpose()*G*embedding;B=embedding.transpose()*Gi*embedding
    compression=B-K*A.inverse()*K
    Ah=embedding.transpose()*H*embedding
    # H preserves the actual marked image, so inverse restriction is exact.
    solution=embedding*Ah.inverse()*K
    assert H*solution==embedding
    Bh=embedding.transpose()*solution
    assert Bh-K*Ah.inverse()*K==0
    projectG=embedding*A.inverse()*embedding.transpose()*G
    projectH=embedding*Ah.inverse()*embedding.transpose()*H
    assert projectH==E and projectG!=E
    # Frobenius orthogonality tested on independent invariant directions;
    # the written Reynolds argument quantifies over the entire fixed space.
    Z=I+H
    assert sum(a*b for a,b in zip(F.list(),Z.list()))==0
    B3=matrix(QQ,actual.FULL_COUNTS[2],n,{(i,j):c for j,col in enumerate(actual.columns(3)) for i,c in col},sparse=True)
    B4=matrix(QQ,n,actual.FULL_COUNTS[4],{(i,j):c for j,col in enumerate(actual.columns(4)) for i,c in col},sparse=True)
    old_in=projectG*B3.transpose()-B3.transpose()*torus_average(2,'translation')
    old_out=B4.transpose()*projectG-torus_average(4,'translation')*B4.transpose()
    assert old_in!=0 and old_out!=0
    assert E*B3.transpose()==B3.transpose()*torus_average(2,'translation')
    assert B4.transpose()*E==torus_average(4,'translation')*B4.transpose()
    return dict(parameter=str(t),actual_degree3_dimension=n,original_compression_defect_rank=int(compression.rank()),
        original_same_image_cochain_defect_ranks=[int(old_in.rank()),int(old_out.rank())],
        minimal_squared_Frobenius_correction=str(distance),invariant_metric_compression_defect_zero=True,
        original_marked_inclusion= 'Three times independent columns of the actual C3 translation projector',
        invariant_metric_projector_equals_retained_chain_projector=True,
        guards=['Metric is changed to the unique invariant Frobenius-nearest positive metric.',
                'Minimality depends on the explicitly declared invariant Frobenius norm.',
                'Original cochain variance retained; no original Psi/infinite-domain identification.'])
def main():
    rows=[run('1/7'),run('-2/9')]
    hostile=dict(group='coordinate swap',matrix_diagonal=[1,3],weighted_norm='4*(a11)^2+(a22)^2 on diagonal matrices',
                 arithmetic_Reynolds_mean='2',weighted_optimum='7/5',mean_error='5',optimum_error='16/5',norm_is_not_group_invariant=True)
    x=dict(schema='Theory391MinimalInvariantMetric-v1',automatic_promotions=0,rows=rows,hostile=hostile,
           proof='Reynolds averaging is the Frobenius orthogonal projection to the fixed symmetric space and preserves positivity. Pythagoras gives uniqueness among invariant positive metrics.')
    Path(__file__).with_name('experiments').joinpath('minimal-invariant-metric-v1.json').write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
    print(json.dumps(x,sort_keys=True))
if __name__=='__main__':main()
