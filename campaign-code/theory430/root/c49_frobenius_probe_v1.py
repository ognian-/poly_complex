"""New normalized cubic-cover point-count probe, not yet a geometric theorem."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent
def count(p,n):
    K=GF(p**n,'a');Q=K.cardinality();cube=lambda u:1 if not u else (3 if u**((Q-1)//3)==1 else 0)
    c4=cube(K(2))+cube(-K(1)/32) # infinity, x=-1 normalizedunit
    c5=cube(K(32))+cube(K(1)/16)
    base=1
    for x in K:
        yy=x*(x+1)*(x+9)
        ys=[K(0)]if yy==0 else yy.sqrt(all=True)if yy.is_square()else []
        for y in ys:
            base+=1
            if x==0:c4+=cube(K(2));c5+=1;continue
            if x==-1:continue
            if x==-9:c4+=1;c5+=1;continue
            A=(x+1)*y;dd=A-8*x
            if dd==0:c4+=1;c5+=1;continue
            c4+=cube(2*A/dd);c5+=cube(32*x*A/dd**2)
    return dict(extension=n,field_size=int(Q),E=int(base),D4=int(c4),D5=int(c5))
def frob(p,g,counts,key):
    traces=[ZZ(p**n+1-counts[n-1][key])for n in range(1,g+1)];a=[ZZ(1)]
    for k in range(1,g+1):a.append(-sum(a[k-i]*traces[i-1]for i in range(1,k+1))/k)
    assert all(x in ZZ for x in a)
    coeff=a+[p**(k-g)*a[2*g-k]for k in range(g+1,2*g+1)]
    R=PolynomialRing(ZZ,'X');X=R.gen();return R(sum(coeff[i]*X**(2*g-i)for i in range(2*g+1)))
out=[]
for p in [7,13]:
    cs=[]
    for n in range(1,6):
        row=count(p,n);cs.append(row);print(p,n,row,flush=True)
    fs={key:frob(p,g,cs,key)for key,g in [('E',1),('D4',4),('D5',5)]}
    for f in fs.values():assert f.is_monic()
    for key in ['D4','D5']:assert fs[key]%fs['E']==0
    out.append(dict(prime=p,counts=cs,polynomials={key:str(f)for key,f in fs.items()},factorizations={key:str(f.factor())for key,f in fs.items()},prym_factors={key:str((fs[key]//fs['E']).factor())for key in ['D4','D5']}))
    (D/'c49-frobenius-probe-partial-v1.json').write_text(json.dumps(dict(status='EXPLORATORY-PENDING-NORMALIZATION-REVIEW',rows=out,automatic_promotions=0),indent=2)+'\n')
(D/'c49-frobenius-probe-output-v1.json').write_text(json.dumps(dict(schema='Theory430C49FrobeniusProbe-v1',status='COMPUTATIONAL-CANDIDATE',rows=out,normalization_units=dict(D4=['x0:2','xminus1:-1/32','infinity:2'],D5=['xminus1:1/16','infinity:32']),automatic_promotions=0,root_adjudicated=False),indent=2)+'\n')
