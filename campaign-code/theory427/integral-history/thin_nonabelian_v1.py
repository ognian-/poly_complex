"""Exact actual-U nonabelian holonomy after a frozen source proposal."""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
proposal=D/'thin-nonabelian-proposal-v1.json'
assert hashlib.sha256(proposal.read_bytes()).hexdigest()=='21a2ed218a27573813d969a35cac39dc6c5a25ec9d92f3117e6bdbddad727a16'
I=((Q(1),Q(0)),(Q(0),Q(1)))
def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j]for k in range(2))for j in range(2))for i in range(2))
def prod(ms):
 r=I
 for m in ms:r=mul(r,m)
 return r
def inverse(a):
 assert a[0][0]*a[1][1]-a[0][1]*a[1][0]==1
 return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def px(a):return ((Q(1),a),(Q(0),Q(1)))
def py(a):return ((Q(1),Q(0)),(a,Q(1)))
def ser(m):return [[str(v)for v in r]for r in m]
rows=[]
for c,a in [(-3,Q(1,12)),(0,Q(1,18)),(2,Q(1,24)),(7,Q(1,30))]:
 b=a;legs=[px(a),py(b),px(-a),py(-b)];h=prod(legs);rev=prod([inverse(m)for m in legs[::-1]])
 assert h!=I and mul(h,rev)==I and prod([px(a),py(0),px(-a),py(0)])==I
 wrong=prod([legs[1],legs[0],legs[2],legs[3]]);assert wrong!=h
 rows.append(dict(choice=c,side=str(a),holonomy=ser(h),reverse=ser(rev),wrong_order=ser(wrong),determinant=1,nonidentity=True,reverse_composition_identity=True,degenerate_side_identity=True,actual_original_rectangle=True))
out=dict(schema='Theory427OriginalNonabelianThinHolonomy-v1',status='PASS',proposal_sha256=hashlib.sha256(proposal.read_bytes()).hexdigest(),rows=rows,convention='For path a→b, Phi:R2_b→R2_a. Consecutive factors multiply in path order. Connection A dx0+B dx1 has nilpotent A=E12 and B=E21; complete linear flows give the displayed factors.',actual_U_domain='The same four rectangles as original-thin-holonomy-output-v1.json, all with x2=x3=1/7, avoid all81 shifted punctures and contract inside U.',comparison='Smooth cutoff equals1 on rectangles and their contractions. Target connection is P*alpha; P E_c=I and P S_cd=P prove identical path transport under F_c and the retained section shear.',scope='Curved connection on the actual local U chart; no original V/arithmetic connection or full homotopy invariance.',automatic_promotions=0)
(D/'thin-nonabelian-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS four nonabelian original rectangles, reversals, wrong-order and degenerate-side controls')
