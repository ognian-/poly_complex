"""Independent directional-basis gradient and PT-adjoint normal reconstruction."""
from sage.all import *
from pathlib import Path
import json,time
from itertools import product
OUT=Path(__file__).resolve().parent;ROOT=Path.cwd();R=RealBallField(256);started=time.monotonic()
p=ROOT/'campaign-code/theory427/analytic/npt_stationarity_v1.py';ns={'__file__':str(OUT/'reconstruct_boundary_v1.py')};exec(compile(p.read_text().split('E,P,dr,der=gradient(state)')[0],str(p),'exec'),ns)
def nested(k,z):return z[k]if k in z else nested(k,z['ns'])
blocks=nested('blocks',ns);q=R(ns['q']);lam=R(ns['lam']);base=[[A.change_ring(R)for A in row]for row in ns['state']]
old=json.loads((ROOT/'campaign-code/theory427/analytic/npt-stationarity-output-v1.json').read_text());direction=[[matrix(R,[[QQ(x)for x in row]for row in A])for A in ar]for ar in old['rational_direction']]
claim=json.loads((ROOT/'campaign-code/theory428/analytic/npt-boundary-output-v1.json').read_text());lo,hi=map(QQ,claim['boundary_step_interval']);active=claim['active_corner'];h=R((lo+hi)/2,(hi-lo)/2)
def at(s):return [[a+s*b for a,b in zip(aa,bb)]for aa,bb in zip(base,direction)]
def full(row,r):
    out=matrix(R,27)
    for A,(ids,_)in zip(row,blocks[r]):
        for i,j in product(range(A.nrows()),range(A.ncols())):out[ids[i],ids[j]]=A[i,j]
    return out
def pt(M):
    # Swap the second tensor index by a direct four-index traversal.
    out=matrix(R,27)
    for a,b,c,d in product(range(9),range(3),range(9),range(3)):out[3*a+b,3*c+d]=M[3*a+d,3*c+b]
    return out
ids=[0,10,20]
def corner(arr,r):return pt(full(arr[r],r)).matrix_from_rows_and_columns(ids,ids)
arr=at(h);C=corner(arr,active);adj=C.adjugate();slope=(adj*corner(direction,active)).trace()
assert corner(at(R(lo)),active).det().upper()<0<corner(at(R(hi)),active).det().lower()and slope.lower()>0
assert corner(arr,1-active).det().lower()>0
for r in range(2):
    M=pt(full(arr[r],r));CC=corner(arr,r)
    assert all(M[i,j].is_zero()for i in range(27)for j in range(27)if i!=j and not(i in ids and j in ids))
    assert all(M[i,i].lower()>0 for i in range(27))
    assert all(CC.matrix_from_rows_and_columns([i,j],[i,j]).det().lower()>0 for i in range(3)for j in range(i+1,3))
def logdata(A):
    if A.nrows()==1:return [A[0,0]],[identity_matrix(R,1)],matrix(R,[[A[0,0].log()]])
    gap=((A[0,0]-A[1,1])**2+4*A[0,1]**2).sqrt();ev=[(A.trace()-gap)/2,(A.trace()+gap)/2];assert ev[0].lower()>0
    pr=[(A-ev[1-i]*identity_matrix(R,2))/(ev[i]-ev[1-i])for i in range(2)]
    return ev,pr,sum((ev[i].log()*pr[i]for i in range(2)),matrix(R,2))
data=[[logdata(A)for A in ar]for ar in arr];S=[a+b for a,b in zip(*arr)];pr=[q,1-q]
G=[[lam*(A-diagonal_matrix(R,A.diagonal()))+A-pr[r]*S[k]for k,A in enumerate(ar)]for r,ar in enumerate(arr)]
E=sum((A*(data[r][k][2]-pr[r].log()*identity_matrix(R,A.nrows()))).trace()for r,ar in enumerate(arr)for k,A in enumerate(ar))-sum(x*x.log()for A in S for x in A.diagonal())
EP=sum((G[r][k]*(data[r][k][2]-pr[r].log()*identity_matrix(R,A.nrows()))).trace()for r,ar in enumerate(arr)for k,A in enumerate(ar));assert E.lower()>0
def dlog(r,k,H):
    ev,pro,L=data[r][k];m=len(ev);return sum(((1/ev[i]if i==j else(ev[i].log()-ev[j].log())/(ev[i]-ev[j]))*pro[i]*H*pro[j]for i in range(m)for j in range(m)),matrix(R,m))
def derivative(H):
    HS=[a+b for a,b in zip(*H)];de=R(0);dp=R(0)
    for r,ar in enumerate(arr):
        for k,A in enumerate(ar):
            hh=H[r][k];L=data[r][k][2]-pr[r].log()*identity_matrix(R,A.nrows());dg=lam*(hh-diagonal_matrix(R,hh.diagonal()))+hh-pr[r]*HS[k]
            de+=(hh*L).trace();dp+=(dg*L+G[r][k]*dlog(r,k,hh)).trace()
    de-=sum(hh*x.log()for HH,SS in zip(HS,S)for hh,x in zip(HH.diagonal(),SS.diagonal()))
    return (E*dp-EP*de)/(E*E)
def zeros():return [[matrix(R,A.nrows())for A in ar]for ar in arr]
gradient=zeros();count=0
for r,ar in enumerate(arr):
    for k,A in enumerate(ar):
        for i in range(A.nrows()):
            for j in range(i,A.nrows()):
                H=zeros();H[r][k][i,j]=H[r][k][j,i]=1;v=derivative(H)/(1 if i==j else 2);gradient[r][k][i,j]=gradient[r][k][j,i]=v;count+=1
normal=zeros();Npt=matrix(R,27)
for i,j in product(range(3),range(3)):Npt[ids[i],ids[j]]=adj[i,j]
NN=pt(Npt)
for k,(ix,_)in enumerate(blocks[active]):normal[active][k]=NN.matrix_from_rows_and_columns(ix,ix)
def center(V):
    mu=sum(A.trace()for ar in V for A in ar)/54
    return [[A-mu*identity_matrix(R,A.nrows())for A in ar]for ar in V]
gradient=center(gradient);normal=center(normal)
def dot(U,V):return sum((A*B).trace()for aa,bb in zip(U,V)for A,B in zip(aa,bb))
nn=dot(normal,normal);gn=dot(gradient,normal);H=[[-A+gn/nn*B for A,B in zip(aa,bb)]for aa,bb in zip(gradient,normal)]
td=derivative(H);assert td.upper()<0 and dot(H,normal).contains_zero()and sum(A.trace()for ar in H for A in ar).contains_zero()
assert (td-(-dot(gradient,gradient)+gn*gn/nn)).contains_zero()
out={'schema':'Theory428IndependentBoundaryReview-v1','status':'PASS','boundary_interval':[str(lo),str(hi)],'active_corner':active,'basis_directional_derivatives':count,'method':'Directional derivative separately evaluated on all real symmetric sparse-block basis elements; normal built by the adjoint partial-transpose map on the embedded 3x3 adjugate. At this real block state all remaining complex-Hermitian tangent gradient entries vanish by block preservation.','quotient':str(EP/E),'strict_tangent_descent':str(td),'normal_squared':str(nn),'active_determinant_slope':str(slope),'scope':'One simple-kernel PPT boundary in the two M27 reset corners, actual M9|M3 split; not a global constrained optimum or general M54 result.','elapsed_seconds':time.monotonic()-started,'automatic_promotions':0}
(OUT/'boundary-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent PT boundary and basis gradient',str(td),flush=True)
