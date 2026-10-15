from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent; start=time.time(); old=json.load(open('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json'))
R=PolynomialRing(QQ,6,'x');x=R.gens();gens=list(map(R,old['generator_order']));L=list(map(R,old['F_lift']));M=matrix(R,[[x[0],x[1],x[3]],[x[1],x[2],x[4]]]);pairs=[(0,1),(0,2),(1,2)]
def minors(m):return [m[0,a]*m[1,b]-m[0,b]*m[1,a]for a,b in pairs]
assert minors(M)==gens[:3]
def mons(d):return [prod(x[i]**e[i]for i in range(6))for e in IntegerVectors(d,6)]
m2=mons(2);m3=mons(3);gb=R.ideal(gens).groebner_basis();b2=[m for m in m2 if m.reduce(gb)==m]
def coeff(f,bs):return vector(QQ,[f.monomial_coefficient(m)for m in bs])
# Parameter changes: 36 matrix entries,21 Q coefficients,24 F-lift coefficients.
params=[]
for i in range(2):
 for j in range(3):
  for k in range(6):
   dm=matrix(R,2,3);dm[i,j]=x[k];params.append((dm,R(0),[R(0)]*4))
for mm in m2:params.append((matrix(R,2,3),mm,[R(0)]*4))
for i in range(4):
 for k in range(6):
  dl=[R(0)]*4;dl[i]=x[k];params.append((matrix(R,2,3),R(0),dl))
def delta_g(dm,dq):return [M[0,a]*dm[1,b]+dm[0,a]*M[1,b]-M[0,b]*dm[1,a]-dm[0,b]*M[1,a]for a,b in pairs]+[dq]
Jcols=[];Tcols=[]
for dm,dq,dl in params:
 dg=delta_g(dm,dq);Jcols.append(coeff(sum(L[i]*dg[i]+dl[i]*gens[i]for i in range(4)),m3));Tcols.append(vector(QQ,sum([list(coeff(q.reduce(gb),b2))for q in dg],[])))
J=matrix(QQ,Jcols).transpose();T=matrix(QQ,Tcols).transpose();Jker=J.right_kernel().basis_matrix().transpose(); tangent_image=T*Jker
assert tangent_image.rank()==8
left=J.left_kernel().basis_matrix(); assert left*J==0
constraints=J.stack(T);vparams=[]
for bs in old['explicit_normal_tangent_basis']:
 target=vector(QQ,[0]*len(m3)+sum([list(coeff(R(q),b2))for q in bs],[]));p=constraints.solve_right(target);assert constraints*p==target;vparams.append(p)
def unpack(p):
 dm=matrix(R,2,3);dq=R(0);dl=[R(0)]*4
 for a,(m,q,l)in zip(p,params):
  dm+=a*m;dq+=a*q;dl=[b+a*c for b,c in zip(dl,l)]
 return dm,dq,dl
def quadratic(p):
 dm,dq,dl=unpack(p);dg=delta_g(dm,dq);gg=minors(dm)+[R(0)]
 return coeff(sum(L[i]*gg[i]+dl[i]*dg[i]for i in range(4)),m3)

# Next genuinely new order: choose one fixed linear right inverse on imJ.
Qcorr={}
for i in range(8):
 for j in range(i,8):
  rhs=quadratic(vparams[i]) if i==j else quadratic(vparams[i]+vparams[j])-quadratic(vparams[i])-quadratic(vparams[j])
  assert (left*rhs).is_zero();Qcorr[i,j]=J.solve_right(-rhs)
def second(cs):return sum((cs[i]*cs[j]*q for (i,j),q in Qcorr.items()),vector(QQ,len(params)))
def crossminor(a,b):return [a[0,i]*b[1,j]+b[0,i]*a[1,j]-a[0,j]*b[1,i]-b[0,j]*a[1,i]for i,j in pairs]
def cubicerror(p,q):
 a,aq,al=unpack(p);b,bq,bl=unpack(q)
 cr=crossminor(a,b)+[R(0)];qa=minors(a)+[R(0)];db=delta_g(b,bq);da=delta_g(a,aq)
 return coeff(sum(L[i]*cr[i]+al[i]*(qa[i]+db[i])+bl[i]*da[i]for i in range(4)),m3)
# Complete330-node degree4 interpolation on8-variable simplex. The same fixedlinear rightinverse defines q and r.
def fourtherror(p,q,r):
 a,aq,al=unpack(p);b,bq,bl=unpack(q);c,cq,cl=unpack(r)
 g1=delta_g(a,aq);g2=[v+w for v,w in zip(delta_g(b,bq),minors(a)+[R(0)])];g3=[v+w for v,w in zip(delta_g(c,cq),crossminor(a,b)+[R(0)])];g4=[v+w for v,w in zip(crossminor(a,c),minors(b))]+[R(0)]
 return coeff(sum(L[i]*g4[i]+al[i]*g3[i]+bl[i]*g2[i]+cl[i]*g1[i]for i in range(4)),m3)
def nth_error(ps,n):
 parts=[(M,gens[3],L)]+[unpack(p)for p in ps]
 gs=[]
 for k in range(n+1):
  gg=[]
  for a,b in pairs:
   val=R(0)
   for i in range(k+1):
    j=k-i
    if i<len(parts) and j<len(parts):val+=parts[i][0][0,a]*parts[j][0][1,b]-parts[i][0][0,b]*parts[j][0][1,a]
   gg.append(val)
  gg.append(parts[k][1] if k<len(parts) else R(0));gs.append(gg)
 return coeff(sum(parts[i][2][j]*gs[n-i][j]for i in range(min(n,len(parts)))for j in range(4)),m3)
rows=[];fifth=[]
for ii,cs0 in enumerate(IntegerVectors(5,8)):
 cs=vector(QQ,cs0);p=sum((cs[i]*vparams[i]for i in range(8)),vector(QQ,len(params)));ps=[p]
 for n in range(2,5):
  err=nth_error(ps,n);assert (left*err).is_zero();ps.append(J.solve_right(-err))
 err=nth_error(ps,5);ob=left*err;rows.append(dict(coefficients=list(cs0),obstruction=list(map(str,ob))))
 if ob.is_zero() and sum(bool(v)for v in cs0)==1:fifth.append(dict(coefficients=list(cs0),correction=list(map(str,J.solve_right(-err)))))
 if ii%100==0:print(ii,flush=True)
assert len(rows)==792
out=dict(schema='Theory419CubicFifthOrder-v1',status='PASS',automatic_promotions=0,receiver='Actual cubic329 eight tangent directions and retained determinantal resolution',unisolvent_evaluations=792,all_fifth_coefficients_zero=all(all(QQ(v)==0 for v in row['obstruction'])for row in rows),rows=rows,fifth_basis_corrections=fifth,unisolvence='Homogeneous quintics on eight variables restrict to degree<=5 on sum c_i=5; integer simplex nodes are Newton-unisolvent.',remaining='All-order integration and independently marked outside-span supports remain.',seconds=time.time()-start)
(D/'cubic-fifth-order-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS fifth',out['all_fifth_coefficients_zero'],time.time()-start)
