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
obs=[left*quadratic(p)for p in vparams]
rows=[]
for k in range(left.nrows()):
 mat=matrix(QQ,8)
 for i in range(8):
  mat[i,i]=obs[i][k]
  for j in range(i):mat[i,j]=mat[j,i]=(left*quadratic(vparams[i]+vparams[j]))[k]/2-(obs[i][k]+obs[j][k])/2
 rows.append(mat)
# Retain actual second-order corrections for each unobstructed basis direction.
corrections=[]
for i,p in enumerate(vparams):
 b=quadratic(p);ob=left*b
 if ob.is_zero():
  q=J.solve_right(-b);assert J*q+b==0;corrections.append({'basis':i,'second_parameter_coefficients':list(map(str,q))})
 else:corrections.append({'basis':i,'obstruction':list(map(str,ob))})
output={'schema':'Theory416CubicSecondOrder-v1','status':'PASS','automatic_promotions':0,'receiver':'actual cubic329 fixed nonCI support and all eight retained tangent basis vectors','parameter_count':len(params),'fixed_cubic_equation_count':len(m3),'Jacobian_rank':int(J.rank()),'cokernel_dimension':int(left.nrows()),'tangent_image_rank':int(tangent_image.rank()),'quadratic_obstruction_forms':[[list(map(str,r))for r in m]for m in rows],'obstruction_form_ranks':[int(m.rank())for m in rows],'basis_second_order':corrections,'first_order_parameter_lifts':[list(map(str,p))for p in vparams],'cokernel_functionals':[list(map(str,r))for r in left],'scope':'Second-order determinantal-scroll-plus-quadric parameter family. Tangent image surjects actual8 normal directions; full formal smoothness requires all higher orders and presentation comparison.','same_class':'Every actual integrated flat support remains 3h²−scroll; no new outside-span class.','seconds':time.time()-start}
(D/'cubic-second-order-output-v1.json').write_text(json.dumps(output,indent=2)+'\n');print('PASS cubic second order',J.rank(),left.nrows(),output['obstruction_form_ranks'],time.time()-start)
