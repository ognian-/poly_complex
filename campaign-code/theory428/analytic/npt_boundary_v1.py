"""Certified rational isolation of actual PPT boundary and its full tangent test."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import pin
D=Path(__file__).parent;p=Path('campaign-code/theory427/analytic/npt_stationarity_v1.py');src=p.read_text().split('E,P,dr,der=gradient(state)')[0];ns={'__file__':str(D/'npt_boundary_v1.py')};exec(compile(src,str(p),'exec'),ns)
R=RealBallField(256);state=[[A.change_ring(R)for A in row]for row in ns['state']];q=ns['q'];lam=ns['lam']
def get(k,z=ns):
 if k in z:return z[k]
 return get(k,z['ns'])
blocks=get('blocks');old=json.load(open('campaign-code/theory427/analytic/npt-stationarity-output-v1.json'));direction=[[matrix(R,[[QQ(x)for x in rr]for rr in A])for A in ar]for ar in old['rational_direction']]
def full(arr,r):
 M=matrix(R,27)
 for A,(ids,_)in zip(arr[r],blocks[r]):
  for i,ii in enumerate(ids):
   for j,jj in enumerate(ids):M[ii,jj]=A[i,j]
 return M

def pt(M):
 N=matrix(R,27)
 for i in range(27):
  for j in range(27):N[3*(i//3)+j%3,3*(j//3)+i%3]=M[i,j]
 return N

def point(h):return [[A+h*H for A,H in zip(ar,hr)]for ar,hr in zip(state,direction)]
def corner(arr,r):return pt(full(arr,r)).matrix_from_rows_and_columns([0,10,20],[0,10,20])
lo=QQ(0);hi=QQ(1)/10**4
assert min(corner(state,r).det().lower()for r in range(2))<0
assert all(corner(point(R(hi)),r).det().lower()>0 for r in range(2))
for _ in range(180):
 mid=(lo+hi)/2;ds=[corner(point(R(mid)),r).det()for r in range(2)]
 if all(x.lower()>0 for x in ds):hi=mid
 elif any(x.upper()<0 for x in ds):lo=mid
 else:break
rr=next(r for r in range(2)if corner(point(R(lo)),r).det().upper()<0)
h=R((lo+hi)/2,(hi-lo)/2);arr=point(h);C=corner(arr,rr);DH=corner(direction,rr)
left=corner(point(R(lo)),rr).det();right=corner(point(R(hi)),rr).det();der=(C.adjugate()*DH).trace();assert left.upper()<0<right.lower()and der.lower()>0
assert corner(arr,1-rr).det().lower()>0
# Uniform full27x27 partial-transpose structure and strict positive transverse spectrum.
pt_lower=[]
for r in range(2):
 M=pt(full(arr,r));CC=corner(arr,r);assert all(M[i,j].is_zero()for i in range(27)for j in range(27)if i!=j and not(i in[0,10,20]and j in[0,10,20]))
 others=[M[i,i]for i in range(27)if i not in[0,10,20]];two=[CC.matrix_from_rows_and_columns(ids,ids).det()for ids in [[0,1],[0,2],[1,2]]]
 assert min(x.lower()for x in others+list(CC.diagonal())+two)>0
 bound=sum(two)/CC.trace()if r==rr else CC.det()/sum(two);pt_lower.append(min([bound]+others,key=lambda x:x.lower()))
floor=min((A.det()/A.trace()if A.nrows()==2 else A[0,0]for row in arr for A in row),key=lambda x:x.lower());assert floor.lower()>0

def spectral(A,H):
 if A.nrows()==1:return matrix(R,[[A[0,0].log()]]),matrix(R,[[H[0,0]/A[0,0]]])
 gap=((A[0,0]-A[1,1])**2+4*A[0,1]**2).sqrt();es=[(A.trace()-gap)/2,(A.trace()+gap)/2];assert es[0].lower()>0 and gap.lower()>0
 Id=identity_matrix(R,2);pr=[(A-es[1-i]*Id)/(es[i]-es[1-i])for i in range(2)];logs=[x.log()for x in es]
 L=sum((logs[i]*pr[i]for i in range(2)),matrix(R,2));DL=sum(((1/es[i]if i==j else(logs[i]-logs[j])/(es[i]-es[j]))*pr[i]*H*pr[j]for i in range(2)for j in range(2)),matrix(R,2));return L,DL
logs=[[spectral(A,identity_matrix(R,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*identity_matrix(R,A.nrows())for A in arr[r]]for r in range(2)]
S=[A+B for A,B in zip(arr[0],arr[1])];E=R(0);P=R(0)
for r in range(2):
 pr=q if r==0 else 1-q
 for k,A in enumerate(arr[r]):
  G=lam*(A-diagonal_matrix(R,A.diagonal()))+A-pr*S[k];E+=(A*logs[r][k]).trace();P+=(G*logs[r][k]).trace()
for A in S:
 for x in A.diagonal():E-=x*(27*x).log()
assert E.lower()>0
grad=[]
for r in range(2):
 pr=q if r==0 else 1-q;row=[]
 for k,A in enumerate(arr[r]):
  G=lam*(A-diagonal_matrix(R,A.diagonal()))+A-pr*S[k];lr=logs[r][k];gp=lam*(lr-diagonal_matrix(R,lr.diagonal()))+(1-pr)*(lr-logs[1-r][k])+spectral(A,G)[1];ge=lr-R(QQ(27)/pr).log()*identity_matrix(R,A.nrows())-diagonal_matrix(R,[(pr*x).log()for x in S[k].diagonal()]);row.append((E*gp-P*ge)/(E*E))
 grad.append(row)
mu=sum(A.trace()for row in grad for A in row)/54;grad=[[A-mu*identity_matrix(R,A.nrows())for A in row]for row in grad]
adj=C.adjugate();normal=[[matrix(R,A.nrows())for A in row]for row in arr]
for i in range(3):
 ix=10*i;kk=next(k for k,(ids,_)in enumerate(blocks[rr])if ix in ids);jj=blocks[rr][kk][0].index(ix);normal[rr][kk][jj,jj]=adj[i,i]
for kk,(i,j)in enumerate([(0,1),(0,2),(1,2)]):normal[rr][kk][0,1]=normal[rr][kk][1,0]=adj[i,j]
mu=sum(A.trace()for row in normal for A in row)/54;normal=[[A-mu*identity_matrix(R,A.nrows())for A in row]for row in normal]
dot=lambda A,B:sum((a*b).trace()for ar,br in zip(A,B)for a,b in zip(ar,br));nn=dot(normal,normal);assert nn.lower()>0;gn=dot(grad,normal);td=-dot(grad,grad)+gn*gn/nn;assert td.upper()<0
out=dict(schema='Theory428ActualPPTBoundaryKKT-v1',status='PASS-CERTIFIED-BOUNDARY-AND-TANGENT-DESCENT',input=pin(p),initial_state='Exact final426 state reconstructed by427; no new normalization or receiver substitution',boundary_step_interval=[str(lo),str(hi)],boundary_step_display=str(h),active_corner=rr,active_determinant_at_left=str(left),active_determinant_at_right=str(right),active_determinant_derivative_on_interval=str(der),full_partial_transpose_dimensions=[27,27],full_PT_nullities_at_unique_root=[1 if r==rr else 0 for r in range(2)],positive_transverse_PT_eigenvalue_lower_bounds=list(map(str,pt_lower)),minimum_state_eigenvalue_lower=str(floor),boundary_quotient_enclosure=str(P/E),tangent_definition='H=-g+(<g,N>/<N,N>)*N at the unique root, where g is the full tracezero quotient gradient and N is the tracezero active determinant normal. Its trace and active determinant derivative vanish by this exact algebraic definition.',tangent_quotient_derivative_enclosure=str(td),normal_squared_norm=str(nn),root_proof='Opposite certified determinant signs at rational endpoints and strictly positive derivative on the entire interval give a unique root. All other PT eigenvalues and all state eigenvalues are uniformly positive by explicit block structure and principal minors. No numerical root is substituted for the boundary.',KKT_conclusion='At this actual PPT boundary the full tracezero gradient has a nonzero tangent component with certified negative derivative. The simple-kernel implicit-function theorem yields a local rank-preserving boundary curve; this point fails its constrained KKT condition.',guard='ActualM9|M3 partial transpose in both reset corners only; one checked line and boundary component. No fullM54/spatial/global optimum or geometric/physical-clock result. EP>=2alphaD_E unchanged.',remaining='Seek an actual constrained stationary point or global lower bound with full conditional marginal and original geometric/spatial maps.',automatic_promotions=0,native_composable=False)
(D/'npt-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out['boundary_step_display'],out['tangent_quotient_derivative_enclosure'])
