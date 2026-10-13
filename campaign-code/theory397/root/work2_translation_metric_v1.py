"""Actual Work2 dual chain metric and the distinct Theory348 local metric."""
from pathlib import Path
from itertools import product, combinations
from hashlib import sha256
from fractions import Fraction
import json, sys
from sage.all import QQ, ZZ, matrix, vector

R=Path(__file__).resolve().parents[3]; D=Path(__file__).parent
sys.path.insert(0,str(R/'apoly'))
import theory345_overlap as cells
import theory348_metric as metric348

def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def enc(A):return [[str(x) for x in row] for row in A.rows()]

def main():
    mp='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
    M=matrix(QQ,json.loads((R/mp).read_bytes())['full_marked_comparison']['columns'])
    origins=list(product(range(3),repeat=4)); oi={x:i for i,x in enumerate(origins)}
    axes=list(combinations(range(4),3)); w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)])
    # Work2 variables are COCHAINS. The chain norm is the inverse Riesz form.
    HC=matrix.diagonal(QQ,[a**-2 for a in w]); HCdual=matrix.diagonal(QQ,[a*a for a in w])
    assert HC*HCdual==matrix.identity(QQ,324)
    def lift(A):
        Q=matrix(QQ,324,324,sparse=True)
        for a in axes:
            for (i,j),v in A.dict().items():Q[cells._address(origins[i],a),cells._address(origins[j],a)]=v
        return Q
    def shift(h):
        return matrix(QQ,81,81,{(oi[tuple((x[k]+h[k])%3 for k in range(4))],i):1 for i,x in enumerate(origins)},sparse=True)
    gs=matrix(QQ,324,324,[metric348.metric_at(3,[int(i==j) for i in range(324)],Fraction(1,5)) for j in range(324)]).transpose()
    assert gs==gs.transpose() and gs.det()==1
    assert gs[:2,:2]==matrix(QQ,[[QQ(26)/25,QQ(1)/5],[QQ(1)/5,1]])
    stable=[]; stable348=[]
    for h in origins:
        T=lift(shift(h))
        if T.transpose()*HCdual*T==HCdual:stable.append(list(h))
        if T.transpose()*gs*T==gs:stable348.append(list(h))
    assert stable==[list(h) for h in origins if h[3]==0]
    assert stable348==[[0,0,0,0]]
    rows=[]
    for axis in range(4):
        P=sum((shift(tuple(n if k==axis else 0 for k in range(4))) for n in range(3)),matrix(QQ,81,81,sparse=True))/3
        Q=lift(P); defect=Q.transpose()*HCdual-HCdual*Q
        fixed=[i for i in range(85) if Q*M.column(i)==M.column(i)]
        localdef=Q.transpose()*gs-gs*Q
        assert Q*Q==Q and len(fixed)==3 and localdef!=0
        assert (defect==0)==(axis!=3)
        rows.append(dict(averaged_axis=axis,fixed_literal_marks=fixed,
                         Work2_dual_chain_selfadjoint=bool(defect==0),
                         Work2_adjoint_defect_rank=int(defect.rank()),
                         Theory348_local_metric_selfadjoint=False,
                         Theory348_defect_rank=int(localdef.rank())))
    P=matrix(QQ,81,81,lambda i,j:QQ(sum(a==b for a,b in zip(origins[i],origins[j]))-1)/27)
    Q=lift(P); defect=Q.transpose()*HCdual-HCdual*Q
    assert defect!=0 and Q.transpose()*gs!=gs*Q
    N=M.matrix_from_columns(list(range(80))+list(range(81,85)))
    G=N.transpose()*HCdual*N
    Gi=25*G;assert Gi.denominator()==1
    deti=ZZ(Gi.det());det=QQ(deti)/25**84
    assert det>0 and G.rank()==84
    # Cochain minimum at specified independent periods z has inverse this Gram.
    S=HCdual*N*G.inverse()
    assert N.transpose()*S==matrix.identity(QQ,84)
    assert S.transpose()*HC*S==G.inverse()
    # Exact stationarity and strict remainder prove the unique equality minimum.
    assert HC*S==N*G.inverse()
    out=dict(schema='Theory397ActualWork2TranslationMetric-v1',automatic_promotions=0,
        inputs=[pin(mp),pin('apoly/theory345_overlap.py'),pin('apoly/theory348_metric.py'),pin('campaign-code/theory386/integral-history/work2_metric_v1.py')],
        literal_address='4*lexicographic_base3_origin_index+three_axis_subset_index',
        Work2_cochain_metric='diag((1+(j mod3)/5)^(-2))',
        dual_chain_metric='diag((1+(j mod3)/5)^2)',
        Work2_translation_stabilizer=stable,Theory348_t_one_fifth_stabilizer=stable348,
        axis_average_comparisons=rows,signed_four_axis_Work2_defect_rank=int(defect.rank()),
        independent_mark_indices=list(range(80))+list(range(81,85)),
        independent_weighted_chain_Gram=enc(G),
        integer_scaled_Gram_determinant=str(deti),weighted_Gram_determinant=str(det),
        marked84simplex_CM_determinant=str(-2**84*det),
        equality_section=enc(S),period_energy_matrix=enc(G.inverse()),
        exact_stationarity_and_all85_relation_checked=bool(M.column(80)==-sum((M.column(i) for i in range(80)),vector(QQ,324))),
        guards=['This is the actual Work2 equality objective with its dual chain metric, not a smooth U metric or density.',
                'The exact equality section minimizes only the fixed84 period affine space; Work2 box constraints and sector choice remain separate.',
                'The distinct original Theory348 local shear metric is evaluated at the permitted rational parameter1/5; no translation symmetry is borrowed from Work2.',
                'The positive averages retain exactly3torus marks, not all85. Their cup defects persist.',
                'The weighted chain-vector Cayley–Menger determinant is not a geometric Hodge polarization.'],
        native_composition=False,whole_parent_closed=False)
    (D/'work2-translation-metric-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print('PASS Work2 stabilizer27; original348 stabilizer1; axis defects',[r['Work2_adjoint_defect_rank']for r in rows], 'signedrank',defect.rank(),flush=True)
if __name__=='__main__':main()
