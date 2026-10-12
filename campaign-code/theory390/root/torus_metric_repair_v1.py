"""Exact same-image metric obstruction and changed invariant metric repair."""
import json
import sys
from pathlib import Path
from sage.all import QQ, matrix
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'campaign-code/theory389/root'))
from nonproduct_scale_service_v1 import actual, torus_average, need


def summary(A):
    entries=[(int(a),int(b),str(x)) for (a,b),x in sorted(A.dict().items()) if x]
    return dict(rank=int(A.rank()), nonzero_entries=len(entries), witnesses=entries[:12])


def run(q):
    t=QQ(q)
    Bs={k:matrix(QQ,actual.FULL_COUNTS[k-1],actual.FULL_COUNTS[k],
                 {(i,j):c for j,col in enumerate(actual.columns(k)) for i,c in col},sparse=True)
        for k in range(1,5)}
    E={k:torus_average(k,'translation') for k in range(5)}
    n=actual.FULL_COUNTS[3]
    I=matrix.identity(QQ,n,sparse=True);G=matrix(I)
    G[0,0]=1+t*t;G[0,1]=G[1,0]=t
    cols=E[3].pivots();R=3*E[3].matrix_from_columns(cols)
    A=R.transpose()*G*R
    P=R*A.inverse()*R.transpose()*G
    need(P*P==P and P.transpose()*G==G*P and P*R==R,'unique same-image metric projector')
    incoming=P*Bs[3].transpose()-Bs[3].transpose()*E[2]
    outgoing=Bs[4].transpose()*P-E[4]*Bs[4].transpose()
    need(incoming!=0 or outgoing!=0,'original metric forces a chain defect')
    # Average the ACTUAL cochain metric over the finite geometric translations.
    translations=[]
    for step in range(3):
        T=matrix(QQ,n,n,sparse=True)
        for j in range(n):
            origin,axes=actual.cells._decode(3,j);origin=list(origin)
            origin[0]=(origin[0]+step)%3
            T[actual.cells._address(tuple(origin),axes),j]=1
        translations.append(T)
    H=sum((T.transpose()*G*T for T in translations),matrix(QQ,n,n))/3
    need(H*E[3]==E[3]*H,'changed invariant cochain metric')
    need(H!=G,'metric receiver actually changed')
    L=Bs[3].transpose()*Bs[3]*H+H.inverse()*Bs[4]*Bs[4].transpose()
    need(L*E[3]==E[3]*L,'both adjoints now preserve retained scales')
    return dict(parameter=str(t),carrier='actual Theory348 completed four-torus cochains',
                original_same_image_metric_projector=dict(
                    unique=True,incoming_defect=summary(incoming),outgoing_defect=summary(outgoing),
                    entrywise_nonnegative=all(x>=0 for x in P.list())),
                changed_metric=dict(formula='(G+T^tGT+(T^2)^tGT^2)/3',
                    distinct_from_original=True,positive_definite_proof='Average of three positive definite congruences.',
                    scale_projector='original full C3 translation average',
                    incoming_adjoint_defect=summary(Bs[3]*H*E[3]-E[2]*Bs[3]*H),
                    outgoing_adjoint_defect=summary(H.inverse()*Bs[4]*E[4]-E[3]*H.inverse()*Bs[4]),
                    hodge_commutator=summary(L*E[3]-E[3]*L)),
                automatic_promotions=0,
                guards=['Original G and repaired averaged H are different metrics.',
                        'Fixed coarse image and original metric determine a unique orthogonal projection.',
                        'Degree-zero uniform state/positivity retained; no original Psi/domain map follows.'])


if __name__=='__main__':
    out=[run(q) for q in ('1/5','-1/6')]
    dest=Path(__file__).with_name('experiments')/'torus-metric-repair-output-v1.json'
    dest.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print(json.dumps(out,sort_keys=True))
