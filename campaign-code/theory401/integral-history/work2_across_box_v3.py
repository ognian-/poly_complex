from pathlib import Path
from sage.all import *
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w);P=PolynomialRing(QQ,'t');t=P.gen()
old=json.load(open('campaign-code/theory399/integral-history/work2-postwall-release-v1.json'))['results'][0];previous=json.load(open('campaign-code/theory399/integral-history/work2-next-wall-v1.json'));oldx=vector(P,[P(v)for v in previous['full324']]);R=P(previous['radius']);act=[tuple(x)for x in old['active']]+[(13,-1)];free=[i for i in range(324)if i not in {j for j,sg in act}]
BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);G=T.transpose()*(T*T.transpose()).inverse();rhs=Ar*oldx-sum((B.column(i)*sg*R for i,sg in act),vector(P,B.nrows()));u=vector(P,324)
vals=G*vector(P,[rhs[i]for i in ind])
for i,v in zip(free,vals):u[i]=v
for i,sg in act:u[i]=sg*R
assert B*u==Ar*oldx
wall=QQ(previous['global_interval'][1]);assert all(u[i](wall)*w[i]==oldx[i](wall)for i in range(324));print('new active13minus, exact matching at wall',float(wall),flush=True)
lo=QQ(previous['global_interval'][1]);bounds=[]
for i in free:
 for sg in[-1,1]:
  q=R-sg*u[i]
  if q[1]<0:bounds.append((-q[0]/q[1],i,sg))
primal_end=min(x[0]for x in bounds);end=primal_end;assert end>lo
r=json.load(gzip.open('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));win=r['all_secondary_results'][r['winner_indices'][0]];n=vector(QQ,win['integer_periods']);period=A*vector(P,[u[i]*w[i]for i in range(324)])+n;dp=vector(QQ,[q[1]for q in period]);
from sage.numerical.mip import MixedIntegerLinearProgram
def multiplier(uu):
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False)
 for i in free:lp.add_constraint(sum(B[j,i]*v[j]for j in range(B.nrows()))==-2*uu[i])
 for i,sg in act:lp.add_constraint(sg*(2*uu[i]+sum(B[j,i]*v[j]for j in range(B.nrows())))<=0)
 lp.set_objective(0);lp.solve();a=lp.get_values(v);return vector(QQ,[a.get(j,0)for j in range(B.nrows())])
lp=MixedIntegerLinearProgram(maximization=True,solver='PPL');vv=lp.new_variable(nonnegative=False);tt=vv[B.nrows()];lp.add_constraint(tt>=lo);lp.add_constraint(tt<=primal_end)
for i in free:lp.add_constraint(sum(B[j,i]*vv[j]for j in range(B.nrows()))==-2*(u[i][0]+u[i][1]*tt))
for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*tt)+sum(B[j,i]*vv[j]for j in range(B.nrows())))<=0)
lp.set_objective(tt);lp.solve();end=QQ(lp.get_values(vv)[B.nrows()]);assert end>lo
uncapped_kkt_end=end
# Preserve the original integer boxes: stop strictly before their first new integer.
glob0=json.load(gzip.open('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz','rt'))
preperiod=A*vector(P,[u[i]*w[i]for i in range(324)])+n
boxwalls=[]
for i,box in enumerate(glob0['integer_boxes']):
 norm=sum(abs(A[i,j])*w[j]for j in range(324))
 for q,sg,target in [(preperiod[i]-norm*R,-1,min(box)-1),(preperiod[i]+norm*R,1,max(box)+1)]:
  if sg*q[1]>0:
   root=(target-q[0])/q[1]
   if root>lo:boxwalls.append((root,i,sg,target))
firstbox=min(boxwalls)
end=min(end,QQ(2800))
print('KKT end',float(uncapped_kkt_end),'first original box boundary',float(firstbox[0]),firstbox[1:],'certified end',float(end),flush=True)
l0=multiplier(vector(QQ,[q(lo)for q in u]));l1=multiplier(vector(QQ,[q(end)for q in u]));lm=vector(P,l0)+(t-lo)/(end-lo)*vector(P,l1-l0);g=2*u+B.transpose()*lm
assert all(g[i]==0 for i in free)and all(-sg*g[i](e)>=0 for i,sg in act for e in[lo,end])
E=u*u;gaps=[]
for b in r['all_secondary_results']:
 if b['index']==win['index']:continue
 uv=vector(QQ,b['scaled_minimizer']);bl=vector(QQ,b['equality_multipliers']);gr=2*uv+B.transpose()*bl;mus=[-sg*gr[i]for i,sg in b['active_bounds']]
 lower=P(QQ(b['energy']))-(t-1170)*(sum(bl[k]*dp[i]for k,i in enumerate(rows))+sum(mus)*R[1]);gap=lower-E
 assert min(gap(lo),gap(end))>0;gaps.append(dict(index=b['index'],lower=str(lower),gap=str(gap),endpoint_min=str(min(gap(lo),gap(end)))))
from itertools import product
allr=json.load(gzip.open('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','rt'));glob=json.load(gzip.open('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz','rt'));
oldbox=list(glob['integer_boxes']); norms0=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[list(range(ceil(min((period[i]-norms0[i]*R)(lo),(period[i]-norms0[i]*R)(end))),floor(max((period[i]+norms0[i]*R)(lo),(period[i]+norms0[i]*R)(end)))+1))for i in range(85)]
dep=A.left_kernel_matrix(); required=dep*vector(QQ,[q(lo)for q in period]); assert dep*vector(QQ,[q(end)for q in period])==required
sectors=[list(n)for n in product(*boxes)if dep*vector(QQ,n)==required]; print('NEW complete sectors',len(sectors),'boxes changed',[(i,oldbox[i],boxes[i])for i in range(85)if oldbox[i]!=boxes[i]],flush=True)
glob['integer_boxes']=boxes;glob['all_sector_lower_bound_cover']=[dict(integer_periods=n)for n in sectors]
ys=[vector(QQ,y)for y in {tuple(z['dual'])for z in allr['solved_sectors']}]+[vector(QQ,y)for y in glob['dual_vectors']];rights={tuple(z['integer_periods'])for z in r['all_secondary_results']};exc=[]
for b in glob['all_sector_lower_bound_cover']:
 if tuple(b['integer_periods'])in rights:continue
 for yy in ys:
  gap=sum((period[i]-b['integer_periods'][i])*yy[i]for i in range(85))-R
  if min(gap(lo),gap(end))>0:exc.append(dict(integer_periods=b['integer_periods'],dual=list(map(str,yy)),gap=str(gap)));break
 else:
  from fractions import Fraction
  pp=[Fraction(str(period[i]((lo+end)/2)-b['integer_periods'][i]))for i in range(85)]
  sol=ns['M']['exact_sector'](pp,[Fraction(str(v))for v in w],True); yy=vector(QQ,sol['dual']); gap=sum((period[i]-b['integer_periods'][i])*yy[i]for i in range(85))-R
  assert min(gap(lo),gap(end))>0,('newdual gap',str(gap),b['integer_periods'])
  ys.append(yy);exc.append(dict(integer_periods=b['integer_periods'],dual=list(map(str,yy)),gap=str(gap),new_exact_LP=True));print('new dual',len(ys),'gap',float(min(gap(lo),gap(end))),flush=True)
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
# Use exact affine radius, not the inherited loose1/18 envelope.
boxcert=[]
for i,box in enumerate(glob['integer_boxes']):
 lower=min((period[i]-norms[i]*R)(lo),(period[i]-norms[i]*R)(end));upper=max((period[i]+norms[i]*R)(lo),(period[i]+norms[i]*R)(end))
 vals=set(range(ceil(lower),floor(upper)+1))
 assert vals.issubset(set(box)),(i,box,vals,lower,upper)
 boxcert.append(dict(row=i,lower=str(lower),upper=str(upper),allowed_integers=sorted(vals),inherited_box=box))
# A full phase polyhedron: KKT affine maps in all 84 independent equality periods. Primary y retained, Bfree dependencies retained as equations, not discarded.
y=next(yy for yy in ys if sum(abs(z)*v for z,v in zip(yy*A,w))==1 and sum((period[i]-n[i])*yy[i]for i in range(85))==R)
BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);G=T.transpose()*(T*T.transpose()).inverse();Y=vector(QQ,[y[i]for i in rows]);DR=matrix(QQ,1,len(rows),Y)
# Recover a valid original-period change by choosing one equality delta and checking the other85 rows through A.
M=matrix.zero(QQ,324,len(rows));S=sum((B.column(i)*sg for i,sg in act),vector(QQ,B.nrows()));rhs=identity_matrix(QQ,len(rows))-S.column()*DR
for i,sg in act:M[i,:]=sg*DR
for j,i in enumerate(free):M[i,:]=(G*rhs.matrix_from_rows(ind))[j,:]
compat=B*M-identity_matrix(QQ,len(rows));K=compat.right_kernel_matrix();assert K.nrows()>1
mid=(lo+end)/2;base=vector(QQ,[q(mid)for q in u]);choices=[]
for direction in K.rows():
 du=M*direction
 if A*vector(QQ,[du[i]*w[i]for i in range(324)]) in vector(QQ,dp).span if False else False:pass
 if du!=0 and any(du[i]*u[j][1]!=du[j]*u[i][1]for i in range(324)for j in range(10)):
  eps=QQ(1)/10**7;v=base+eps*du;rr=R(mid)+eps*(Y*direction)
  if max(abs(q)for q in v)<=rr:
   try:ll=multiplier(v)
   except Exception:continue
   changedperiod=A*vector(QQ,[v[i]*w[i]for i in range(324)])+n;assert Ar*vector(QQ,[v[i]*w[i]for i in range(324)])==vector(QQ,[changedperiod[i]-n[i]for i in rows]);assert y*(changedperiod-n)==rr
   choices.append(dict(epsilon=str(eps),phase_direction=list(map(str,direction)),full85_periods=list(map(str,changedperiod)),full324_minimizer=list(map(str,[v[i]*w[i]for i in range(324)])),radius=str(rr),multipliers=list(map(str,ll))));break
assert choices
out=dict(schema='Theory401Work2AcrossFirstIntegerBox-v1',complete_sector_count=len(sectors),new_integer_sector_count=len(set(map(tuple,sectors))-{tuple(x['integer_periods'])for x in glob0['all_sector_lower_bound_cover']}),tests=[1,54,55],active_bounds=act,global_interval=[str(lo),str(end)],uncapped_kkt_end=str(uncapped_kkt_end),first_original_box_boundary=[str(firstbox[0]),int(firstbox[1]),int(firstbox[2]),int(firstbox[3])],next_primal_boundary=str(primal_end),actual_wall_type=('primal' if end==primal_end else 'dual multiplier feasibility boundary'),next_primal_events=[[str(a),int(i),int(sg)]for a,i,sg in bounds if a==end],radius=str(R),full324=list(map(str,[u[i]*w[i]for i in range(324)])),all80_energy_gaps=gaps,exact_affine_box_certificate=boxcert,all162_exclusions=exc,endpoint_multipliers=[list(map(str,l0)),list(map(str,l1))],phase_polyhedron=dict(independent_period_coordinates=len(rows),compatibility_dimension=K.nrows(),linear_minimizer_map=[list(map(str,row))for row in M.rows()],compatibility_matrix=[list(map(str,row))for row in compat.rows()],primary_dual=list(map(str,y)),changed_independent_phase=choices,guard='The84-parameter formula is conditional on its explicit equality compatibility, primal bounds, signed multipliers, integer boxes and competing-sector inequalities. Changed phase has winner-sector KKT and global primary dual; no arbitrary-phase all-sector secondary claim.'),automatic_promotions=0)
(D/'work2-across-box-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('nextwall',end,'events',out['next_primal_events'],'phase_dimension',K.nrows(),flush=True)
