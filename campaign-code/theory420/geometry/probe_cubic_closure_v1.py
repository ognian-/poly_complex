from pathlib import Path
import json,time
D=Path(__file__).parent
# The retained parameter differential is a necessary input, reconstructed here;
# no inherited fifth-order interpolation is replayed.
src=Path('campaign-code/theory419/geometry/probe_cubic_fifth_order_v1.py').read_text();exec(src.split('Qcorr={}')[0].replace("D=Path(__file__).parent; ",''))
D=Path(__file__).parent;start=time.time()
def qcross(p,q):return quadratic(p+q)-quadratic(p)-quadratic(q)
def cub(p):
 dm,dq,dl=unpack(p);return coeff(sum(dl[i]*minors(dm)[i]for i in range(3)),m3)
def ctri(p,q,r):return cub(p+q+r)-cub(p+q)-cub(p+r)-cub(q+r)+cub(p)+cub(q)+cub(r)
V=span(QQ,vparams);history=[];failure=None
# Closure under coefficientwise fixed-right-inverse Q and C would prove an
# all-order recursive formal solution for every eight-direction tangent.
for it in range(4):
 bs=list(V.basis());extra=[];tested=0
 for i,p in enumerate(bs):
  for j in range(i,len(bs)):
   q=bs[j];e=quadratic(p)if i==j else qcross(p,q);ob=left*e;tested+=1
   if not ob.is_zero():failure=dict(iteration=it,degree=2,pair=[i,j],obstruction=list(map(str,ob)));break
   extra.append(J.solve_right(-e))
  if failure:break
 if not failure:
  for i,p in enumerate(bs):
   for j in range(i,len(bs)):
    for k in range(j,len(bs)):
     e=ctri(p,bs[j],bs[k]);ob=left*e;tested+=1
     if not ob.is_zero():failure=dict(iteration=it,degree=3,triple=[i,j,k],obstruction=list(map(str,ob)));break
     extra.append(J.solve_right(-e))
    if failure:break
   if failure:break
 nv=span(QQ,bs+extra);history.append(dict(iteration=it,dimension=V.dimension(),tested=tested,extended_dimension=nv.dimension(),failure=failure));print(history[-1],flush=True)
 if failure or nv==V:break
 V=nv
closed=not failure and nv==V
VB=V.basis_matrix().transpose();JV=J*VB
if closed:
 assert V.dimension()==18 and JV.rank()==10
 assert (T*VB*JV.right_kernel().basis_matrix().transpose()).rank()==8
 # Exact nonlinear equations on the18-dimensional slice use10 independent
 # coefficient rows; every other equation is a fixed linear combination.
 piv=list(JV.transpose().pivots());JP=JV.matrix_from_rows(piv)
 assert len(piv)==10
 # Explicit actual nonlinear evaluations and arbitrary tangent formal lifts.
 controls=[]
 for cs in [list(range(1,9)),[1,-2,3,0,1,0,-1,2]]:
  ps=[sum((QQ(a)*vparams[i]for i,a in enumerate(cs)),vector(QQ,len(params)))]
  def nth(ps,n):
   parts=[(M,gens[3],L)]+[unpack(p)for p in ps];gs=[]
   for k in range(n+1):
    gg=[]
    for a,b in pairs:
     gg.append(sum((parts[i][0][0,a]*parts[k-i][0][1,b]-parts[i][0][0,b]*parts[k-i][0][1,a]for i in range(k+1)if i<len(parts)and k-i<len(parts)),R(0)))
    gg.append(parts[k][1]if k<len(parts)else R(0));gs.append(gg)
   return coeff(sum(parts[i][2][j]*gs[n-i][j]for i in range(min(n,len(parts)))for j in range(4)),m3)
  for n in range(2,10):
   e=nth(ps,n);assert (left*e).is_zero();p=J.solve_right(-e);assert p in V;ps.append(p)
  controls.append(dict(tangent=cs,through_order=9,all_corrections_in_closed_slice=True))
else:piv=[];controls=[]
hostile=None
for ii in range(len(params)):
 ee=vector(QQ,len(params));ee[ii]=1
 if ee in V:continue
 ob=left*quadratic(ee)
 if not ob.is_zero():
  hostile=dict(parameter_index=ii,degree=2,obstruction=list(map(str,ob)));break
if hostile is None:
 for ii in range(len(params)):
  for jj in range(ii,len(params)):
   ee=vector(QQ,len(params));ee[ii]+=1;ee[jj]+=1
   if ee in V:continue
   ob=left*quadratic(ee)
   if not ob.is_zero():hostile=dict(parameter_indices=[ii,jj],degree=2,obstruction=list(map(str,ob)));break
  if hostile:break
assert hostile is not None
out=dict(schema='Theory420CubicAllOrderSubspaceAttempt-v1',status='PASS-CLOSED-SLICE' if closed else 'BOUNDED-ATTEMPT',actual_receiver='same cubic329 eight directions',J_shape=list(J.dimensions()),J_rank=int(J.rank()),J_cokernel_dimension=int(left.nrows()),history=history,slice_basis=[list(map(str,r))for r in V.basis_matrix()],slice_dimension=int(V.dimension()),restricted_J_rank=int(JV.rank()),independent_equation_rows=list(map(int,piv)),changed_exact_formal_controls=controls,hostile_outside_slice=hostile,closed_subspace=bool(closed),failure=failure,source_guard=dict(source='2609.18507v1 ConditionA normal sequence',actual_h0=8,actual_chi=7,H1_lower_bound=1,reason='h1=h0+h2-chi=1+h2>=1, so source H1=0 cannot hold. This does not assert obstructedness.'),remaining='Compare this algebraic smooth8-dimensional slice with the entire Hilbert germ if needed; all flat motions retain3h²-scroll and independently marked outside-span H4 carriers remain separate.',automatic_promotions=0,seconds=time.time()-start)
(D/'cubic-closure-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
