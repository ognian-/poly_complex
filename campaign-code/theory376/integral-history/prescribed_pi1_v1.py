"""Exact rational samples for the explicit puncture-avoiding singular-A map."""
from sage.all import matrix,vector,ZZ,QQ,lcm
from itertools import product
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent

def frac(q):return q-q.floor()
def retract(x):
    x=vector(QQ,[frac(q) for q in x])
    cube=vector(ZZ,[(3*q).floor() for q in x])
    center=(vector(QQ,cube)+vector(QQ,[QQ(1)/2]*4))/3
    delta=x-center;radius=max(abs(t) for t in delta)
    assert radius>0
    y=center+delta/(6*radius)
    return vector(QQ,[frac(q) for q in y])

samples=[matrix(ZZ,4,4,0),matrix(ZZ,[[1,2,3,4],[2,4,6,8],[0,0,0,0],[-1,-2,-3,-4]]),
 matrix(ZZ,[[1,0,1,2],[0,1,2,1],[1,1,3,3],[2,-1,0,3]]),
 matrix(ZZ,[[1,1,0,0],[0,1,0,0],[0,0,1,0],[1,2,1,0]])]
assert [a.rank() for a in samples]==[0,1,2,3]
P=[(vector(QQ,v)+vector(QQ,[QQ(1)/2]*4))/3 for v in product(range(3),repeat=4)]
rows=[]
for A in samples:
    k=A.transpose().right_kernel().basis()[0]
    k=vector(ZZ,k*lcm(t.denominator() for t in k))
    assert k and k*A==0
    alpha=QQ(sum(k)+1)/6;j=next(i for i,t in enumerate(k)if t)
    c=vector(QQ,[0]*4);c[j]=alpha/k[j]
    assert k*c==alpha
    puncture_separations=[frac(k*(c-p))for p in P]
    assert all(t and t.denominator() in (2,6)for t in puncture_separations)
    witnesses=[]
    for digits in product(range(3),repeat=4):
        x=vector(QQ,[QQ(v)/7 for v in digits]);ambient=A*x+c;y=retract(ambient)
        assert any((3*t).denominator()==1 for t in y)
        assert frac(k*(ambient-c))==0
        if len(witnesses)<3:witnesses.append({'x':list(map(str,x)),'ambient':list(map(str,ambient)),'native':list(map(str,y))})
    rows.append({'rank':int(A.rank()),'A':[list(map(int,row))for row in A.rows()],
                 'annihilator':list(map(int,k)),'translation':list(map(str,c)),
                 'all81_puncture_character_separations':list(map(str,puncture_separations)),
                 'rational_native_samples':81,'sample_witnesses':witnesses})
out={'status':'PASS','schema':'Theory376PrescribedPi1-v1','rows':rows,
     'classification':'continuous T4 -> actual X3 inducing integer A exists iff det(A)=0',
     'general_proof':'prescribed-matrix-proof-v1.md','automatic_promotions':0,
     'root_adjudicated':False,'native_interface_added':False}
p=OUT/'prescribed-matrix-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','ranks':[r['rank']for r in rows],'native_samples':324,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
