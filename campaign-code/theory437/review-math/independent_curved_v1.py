from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
K=CyclotomicField(8); z=K.gen(); ii=z*z; w=z+z**3; c0=1+ii
R=PolynomialRing(K,'X'); X=R.gen(); Fr=R.fraction_field()
rr=(1+ii*X)/(X+ii)
assert (rr**2+1)*(X+ii)-2*(rr+ii)==0
assert (X+1/X)*(rr+1/rr)==4
assert rr-1/rr==2*ii*(X-1/X)/(X+1/X)
# The other quartic root is boundary (w_curve=0).
assert ((-ii)**2+1)==0
# Pullback tau on columns beta0,beta1.
T=matrix(K,[[0,ii*w/2],[-ii*w,0]])
RQ=diagonal_matrix(K,[-ii,ii]); RX=diagonal_matrix(K,[z,z**3])
assert T*T==-identity_matrix(K,2)
rows=[]
for j in range(4):
 c=c0*ii**j
 sig=matrix(K,[[0,-1/c],[-c,0]])
 inp=vector(K,[1,-c]); out=vector(K,[1,-1/c])
 assert sig*inp==inp
 vals=[out*M*T*inp for M in (identity_matrix(K,2),RQ,RX,RX*RQ)]
 # Geometric graph intersection = -64 Tr(lambda*conj(value)).
 # Coordinates divide the inherited Gram diagonal32.
 lam=-2+w
 coeff=[-2*(lam*v.conjugate()+(lam*v.conjugate()).conjugate()) for v in vals]
 assert all(v in QQ for v in coeff)
 a,b,cx,d=map(QQ,coeff)
 condition=(a-b)*cx+(a+b)*d
 rows.append(dict(c_sheet=j,c=str(c),contractions=list(map(str,vals)),original_coordinates=list(map(str,coeff)),curved_rank_one_condition=str(condition)))
assert rows[0]['original_coordinates']==['-8','8','0','16']
assert all(row['curved_rank_one_condition']=='0' for row in rows)
# Check k=1 and Gram; all m,n exact finite instances, including changed signs.
coords=[]
for m,n in [(-2,1),(1,0),(0,1),(3,-2),(-5,-3)]:
 v=vector(QQ,[-8*n,8*n,0,-8*m])
 assert 32*v.dot_product(v)==2048*(m*m+2*n*n)
 coords.append(dict(m=m,n=n,coordinates=list(map(int,v)),square=int(32*v.dot_product(v))))
rec=dict(schema='Theory437IndependentCurvedMath-v1',status='PASS-ALL-FOUR-SHEETS',automatic_promotions=0,horizontal_graph='R=(1+iX)/(X+i), vvprime=omega, Wprime=2iW/v^4',other_quartic_root='R=-i is boundary',tau_square='hyperelliptic involution',sheets=rows,changed_CM_inputs=coords,scope='Arithmetic checks plus independent geometric derivation required; no automatic marking promotion.',branch_conclusion='The four actual c sheets give different vectors, all in the same V1 for the original CM map. No contradiction to the earlier parameter-germ comparison remains.')
(D/'independent-curved-output-v1.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec,indent=2))
