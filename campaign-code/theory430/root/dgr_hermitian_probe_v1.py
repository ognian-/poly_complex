"""Exact arithmetic accompanying the global reduction proof, not a bounded-minimum claim."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=QuadraticField(-3,'s');s=K.gen();omega=(1+s)/2
H=matrix(K,[[3,s],[-s,3]])
e=[vector(K,[1,0]),vector(K,[omega,0]),vector(K,[0,1]),vector(K,[0,omega])]
E=matrix(QQ,4,4,lambda i,j:((e[i].conjugate()*H*e[j])-(e[i].conjugate()*H*e[j]).conjugate())/s)
old=json.loads((D/'cm-carrier-probe-output-v1.json').read_bytes())
assert E==matrix(QQ,old['CM3']['polarization']) and H.det()==6
R=PolynomialRing(QQ,names=('a','b','c','d'));a,b,c,d=R.gens()
# Trace(s*(a+b omega))=-3b and N(a+b omega)=a²+ab+b².
Q=3*(a*a+a*b+b*b+c*c+c*d+d*d-a*d+b*c)
assert all(z%3==0 for z in Q.coefficients())
QR=matrix(QQ,[[3,QQ(3)/2,0,-QQ(3)/2],[QQ(3)/2,3,QQ(3)/2,0],[0,QQ(3)/2,3,QQ(3)/2],[-QQ(3)/2,0,QQ(3)/2,3]])
assert QR.is_positive_definite()
norm3=[(i,j)for i in range(-3,4)for j in range(-3,4)if i*i+i*j+j*j==3]
assert len(norm3)==6 and all(((i+j*omega)/s).norm()==1 for i,j in norm3)
out=dict(schema='Theory430DGRHermitianComparison-v1',status='EXACT-COMPUTATION-WITH-WRITTEN-PROOF-PENDING-REVIEW',hermitian=[['3','sqrt(-3)'],['-sqrt(-3)','3']],riemann_form=[[str(x)for x in row]for row in E.rows()],determinant=6,norm_polynomial=str(Q),norm_globally_divisible_by=3,positive_definite=True,minimum=3,minimum_proof='Every nonzero norm is a positive integer multiple of3; (1,0) attains3.',reduction_bound='6=ac-N(b)>=2a²/3 with a>=3 implies a=c=3,N(b)=3',norm3_associates=norm3,source_result='Semmel–van Straten a=0 smooth DGR compactification embeds E(j0)^2 by a (1,6) polarization.',comparison='Unique determinant6/minimum>=3 Eisenstein form gives an abstract polarized isomorphism; literal DGR marking/coordinate map not constructed.',sections=dict(h0L=6,h0L2=24,symmetric_square_dimension=21,minimum_missing_quadratic_sections=3),automatic_promotions=0,root_adjudicated=False)
(D/'dgr-hermitian-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],minimum=3,determinant=6)))
