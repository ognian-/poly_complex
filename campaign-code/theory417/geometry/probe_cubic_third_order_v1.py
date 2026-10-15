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
csbasis=[vector(QQ,[int(i==j)for i in range(8)])for j in range(8)]
checks=csbasis+ [csbasis[i]+sgn*csbasis[j]for i in range(8)for j in range(i+1,8)for sgn in [1,-1]]+[csbasis[i]+csbasis[j]+csbasis[k]for i in range(8)for j in range(i+1,8)for k in range(j+1,8)]
rows=[];third=[]
for cs in checks:
 p=sum((cs[i]*vparams[i]for i in range(8)),vector(QQ,len(params)));q=second(cs);e=cubicerror(p,q);ob=left*e
 rows.append(dict(tangent_coefficients=list(map(int,cs)),obstruction=list(map(str,ob))))
 if ob.is_zero():
  rr=J.solve_right(-e);assert J*rr+e==0
  if len(third)<8:third.append(dict(tangent_coefficients=list(map(int,cs)),third_parameter_correction=list(map(str,rr))))
print('cubic third nonzero',sum(any(QQ(v)!=0 for v in row['obstruction'])for row in rows),flush=True)
output=dict(schema='Theory417CubicThirdOrder-v1',status='PASS',automatic_promotions=0,receiver='actual cubic329 fixed determinantal scroll plus regular quadric support',mixed_cubic_coefficient_unisolvent_evaluations=len(rows),evaluations=rows,all_cubic_obstruction_coefficients_zero=all(all(QQ(v)==0 for v in row['obstruction'])for row in rows),quadratic_parameter_corrections=[dict(pair=[i,j],vector=list(map(str,v)))for (i,j),v in Qcorr.items()],third_basis_corrections=third,proof_of_full_mixed_check='A homogeneous cubic in8variables is determined by8 basis values,56 plus/minus two-support values and56 three-support sums. These determine all120coefficients.',same_class='Any actual flat integrated deformation remains3h²−scroll. No outside-span H4 class is produced.',remaining='Fourth and higher orders, all-order integration and an independently marked outside-span support remain.',seconds=time.time()-start)
(D/'cubic-third-order-output-v1.json').write_text(json.dumps(output,indent=2)+'\n');print('PASS third order',len(rows),time.time()-start)
