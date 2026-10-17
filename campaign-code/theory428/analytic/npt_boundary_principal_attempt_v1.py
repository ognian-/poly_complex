"""Actual full partial-transpose boundary and tangential KKT test."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import pin
D=Path(__file__).parent;p=Path('campaign-code/theory427/analytic/npt_stationarity_v1.py');src=p.read_text().split('E,P,dr,der=gradient(state)')[0].replace('return E,P,dr,der','return E,P,dr,der,gr');ns={'__file__':str(D/'npt_boundary_v1.py')};exec(compile(src,str(p),'exec'),ns)
state=ns['state'];gradient=ns['gradient'];cond=ns['cond'];R=ns['R']
def get(k,z=ns):
 if k in z:return z[k]
 return get(k,z['ns'])
blocks=get('blocks');old=json.load(open('campaign-code/theory427/analytic/npt-stationarity-output-v1.json'));direction=[[matrix(AA,[[QQ(x)for x in rr]for rr in A])for A in ar]for ar in old['rational_direction']]
def full(arr,r):
 M=matrix(AA,27)
 for A,(ids,_)in zip(arr[r],blocks[r]):
  for i,ii in enumerate(ids):
   for j,jj in enumerate(ids):M[ii,jj]=A[i,j]
 return M
def pt(M):
 N=matrix(M.base_ring(),27)
 for i in range(27):
  for j in range(27):N[3*(i//3)+j%3,3*(j//3)+i%3]=M[i,j]
 return N
def corner(arr,r):return pt(full(arr,r)).matrix_from_rows_and_columns([0,10,20],[0,10,20])
P=PolynomialRing(AA,'h');h=P.gen();poly=[];roots=[]
for r in range(2):
 C0=corner(state,r);DH=corner(direction,r);pp=(C0.change_ring(P)+h*DH.change_ring(P)).det();poly.append(pp)
 roots.extend((v,r)for v,m in pp.roots(AA)if v>0 and v<QQ(1)/10000)
assert roots
print('ROOTS',len(roots),flush=True)
chosen=None
for root,rr in sorted(roots):
 arr=[[A+root*H for A,H in zip(ar,hr)]for ar,hr in zip(state,direction)]
 if not all(A.trace()>0 and A.det()>0 for ar in arr for A in ar):continue
 ev=[];good=True
 for r in range(2):
  M=pt(full(arr,r));CC=M.matrix_from_rows_and_columns([0,10,20],[0,10,20]);others=[M[i,i]for i in range(27)if i not in[0,10,20]]
  assert all(M[i,j]==0 for i in range(27)for j in range(27)if i!=j and not(i in[0,10,20]and j in[0,10,20]))
  two=[CC.matrix_from_rows_and_columns(ids,ids).det()for ids in [[0,1],[0,2],[1,2]]]
  if not(min(others)>0 and min(CC.diagonal())>0 and min(two)>0 and CC.det()>=0):good=False;break
  lower=sum(two)/CC.trace()if CC.det()==0 else CC.det()/sum(two)
  ev.append([AA(0)]*(1 if CC.det()==0 else 0)+[min(min(others),lower)])
 if not good:continue
 chosen=(root,rr,arr,ev);break
print('POSITIVITY_CHECKED',flush=True)
assert chosen,'No actual PPT boundary along this direction within the frozen search interval'
root,rr,arr,ev=chosen;CB=corner(arr,rr);assert CB.rank()==2
adj=CB.adjugate();normal=[[matrix(AA,A.nrows())for A in ar]for ar in arr]
for i in range(3):
 ix=10*i;kk=next(k for k,(ids,_)in enumerate(blocks[rr])if ix in ids);jj=blocks[rr][kk][0].index(ix);normal[rr][kk][jj,jj]=adj[i,i]
for kk,(i,j)in enumerate([(0,1),(0,2),(1,2)]):normal[rr][kk][0,1]=normal[rr][kk][1,0]=adj[i,j]
# Project within tracezero tangent space, then remove the single active PPT normal.
tr=sum(A.trace()for ar in normal for A in ar)/54;normal=[[A-tr*identity_matrix(AA,A.nrows())for A in ar]for ar in normal]
dot=lambda A,B:sum((a*b).trace()for ar,br in zip(A,B)for a,b in zip(ar,br))
print('BEFORE_GRADIENT',flush=True)
E,Pv,dr,der,gr=gradient(arr);print('AFTER_GRADIENT',flush=True);nn=dot(normal,normal);assert nn>0;coef=dot(normal,dr)/nn;tangent=[[H-coef*N for H,N in zip(hr,nr)]for hr,nr in zip(dr,normal)];assert dot(normal,tangent)==0 and sum(A.trace()for ar in tangent for A in ar)==0
td=sum((G*H.change_ring(R)).trace()for ar,hr in zip(gr,tangent)for G,H in zip(ar,hr));assert td.upper()<0
Nmat=full(normal,rr);# Verify differential determinant matches the actual adjugate normal.
assert (adj*corner(tangent,rr)).trace()==0
out=dict(schema='Theory428ActualPPTBoundaryKKT-v1',status='PASS-EXACT-BOUNDARY-AND-CERTIFIED-TANGENT-DESCENT',input=pin(p),initial_state='Exact final426 state reconstructed by427; no new normalization or receiver substitution',boundary_step=str(R(root)),boundary_step_isolating_interval=[str(QQ(R(root).lower())),str(QQ(R(root).upper()))],active_corner=rr,determinant_polynomials=[list(map(str,p.list()))for p in poly],full_partial_transpose_dimensions=[27,27],full_PT_nullities=[sum(x==0 for x in row)for row in ev],certified_positive_PT_eigenvalue_lower_bounds=[str(R(min(x for x in row if x>0)))for row in ev],minimum_state_eigenvalue=str(R(min(A.det()/A.trace()if A.nrows()==2 else A[0,0]for ar in arr for A in ar))),boundary_quotient=str(Pv/E),tangent_trace_exact_zero=True,tangent_active_determinant_derivative_exact_zero=True,tangent_quotient_derivative=str(td),normal_squared_norm=str(R(nn)),KKT_conclusion='At this first actual PPT point on the checked line the active PT kernel is simple, all other PT eigenvalues and state eigenvalues are positive, and a tracezero tangent direction strictly decreases the full conditional quotient. Therefore this boundary point fails the constrained first-order KKT condition. The implicit-function theorem gives a local rank-preserving PPT-boundary curve in that tangent direction; nearby NPT states approach its quotient.',guard='PPT refers to the actual M9|M3 partial transpose in both reset corners. This does not classify other bipartitions, allM54/spatial directions, all boundary components or global minima. EP>=2alpha D_E remains the source normalization.',remaining='Find an actual constrained stationary candidate or certified global lower bound, and connect the unchanged original smooth/Floer metric and physical clock.',automatic_promotions=0,native_composable=False)
(D/'npt-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual fullPT boundary and tangential KKT failure',out['boundary_step'],out['tangent_quotient_derivative'])
