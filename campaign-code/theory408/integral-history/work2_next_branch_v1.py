from sage.all import *
from pathlib import Path
from itertools import product,combinations
from fractions import Fraction
import json,gzip,sys
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
P=PolynomialRing(QQ,'t');t=P.gen();old=json.load(open('campaign-code/theory407/integral-history/work2-next-branch-v1.json'));H=QQ(old['KKT_interval'][1]);R=P(old['radius']);period=vector(P,[P(x)for x in old['full85_periods']]);n=vector(QQ,old['integer_periods']);act=[tuple(z) for z in old['active_bounds'] if list(z) not in old['zero_active_multipliers']]+[tuple(z) for z in old['new_primal_events']];free=[i for i in range(324)if i not in dict(act)]
BF=B.matrix_from_columns(free);ind=list(BF.T.pivots());T=BF.matrix_from_rows(ind);G=T.T*(T*T.T).inverse();rhs=vector(P,[period[i]-n[i]for i in rows])-sum((B.column(i)*sg*R for i,sg in act),vector(P,len(rows)));u=vector(P,324)
for i,v in zip(free,G*vector(P,[rhs[j]for j in ind])):u[i]=v
for i,sg in act:u[i]=sg*R
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
assert all(u[i](H)==P(old['scaled324'][i])(H)for i in range(324))
from sage.numerical.mip import MixedIntegerLinearProgram
def endpoint(maximize):
 lp=MixedIntegerLinearProgram(maximization=maximize,solver='PPL');v=lp.new_variable(nonnegative=False);tt=v[len(rows)];lp.add_constraint(tt>=0);lp.add_constraint(tt<=54800)
 for i in free:
  for sg in[-1,1]:lp.add_constraint((R-sg*u[i])[0]+(R-sg*u[i])[1]*tt>=0)
  lp.add_constraint(sum(B[j,i]*v[j]for j in range(len(rows)))==-2*(u[i][0]+u[i][1]*tt))
 for i,sg in act:lp.add_constraint(sg*(2*(u[i][0]+u[i][1]*tt)+sum(B[j,i]*v[j]for j in range(len(rows))))<=0)
 lp.set_objective(tt);lp.solve();z=lp.get_values(v);return QQ(z[len(rows)]),vector(QQ,[z.get(j,0)for j in range(len(rows))])
lo,l0=endpoint(False);hi,l1=endpoint(True);assert lo==H and hi>H;lm=vector(P,l0)+(t-lo)/(hi-lo)*vector(P,l1-l0);g=2*u+B.T*lm
assert all(g[i]==0 for i in free);assert all(-sg*g[i](e)>=0 for i,sg in act for e in[lo,hi]);assert all(abs(u[i](e))<=R(e)for i in range(324)for e in[lo,hi]);print('KKT',float(lo),float(hi),flush=True)
# All-sector bound on the new interval; reuse valid norm-one duals as inputs, request a new exact LP only if needed.
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[list(range(ceil(min((period[i]-norms[i]*R)(lo),(period[i]-norms[i]*R)(hi))),floor(max((period[i]+norms[i]*R)(lo),(period[i]+norms[i]*R)(hi)))+1))for i in range(85)];sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];oldcert=json.load(open('campaign-code/theory402/integral-history/work2-secondary-global-v1.json'))['all_sector_dual_cover'];ys=[vector(QQ,z['dual'])for z in oldcert];cert=[];end=hi
for nn in sectors:
 choices=[]
 for y in ys:
  gap=y*(period-vector(QQ,nn))-R
  if gap(lo)>=0:
   cap=min(hi,-gap[0]/gap[1])if gap[1]<0 else hi
   if cap>lo:choices.append((cap,gap,y))
 if not choices:
  sol=ns['M']['exact_sector']([Fraction(str(period[i](lo)-nn[i]))for i in range(85)],[Fraction(str(v))for v in w],True);y=vector(QQ,sol['dual']);gap=y*(period-vector(QQ,nn))-R;assert gap(lo)>=0;cap=min(hi,-gap[0]/gap[1])if gap[1]<0 else hi;choices.append((cap,gap,y));ys.append(y)
 cap,gap,y=max(choices,key=lambda q:q[0]);assert sum(abs(v)*w[i] for i,v in enumerate(A.T*y))<=1;end=min(end,cap);cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap),'right_valid_until':str(cap)})
assert end>lo
raw=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));E=u*u;dp=vector(QQ,[q[1]for q in period]);gaps=[]
for z in raw['all_secondary_results']:
 if vector(QQ,z['integer_periods'])==n:continue
 vv=vector(QQ,z['scaled_minimizer']);ll=vector(QQ,z['equality_multipliers']);gg=2*vv+B.T*ll;mu=[-sg*gg[i]for i,sg in z['active_bounds']];lower=P(QQ(z['energy']))-(t-2800)*(sum(ll[k]*dp[i]for k,i in enumerate(rows))+sum(mu)*R[1]);gap=lower-E;gaps.append({'index':z['index'],'gap':str(gap),'endpoint_min':str(min(gap(lo),gap(end)))})
primary={tuple(z['integer_periods'])for z in raw['all_secondary_results']};outside=[min(P(z['gap'])(lo),P(z['gap'])(end))for z in cert if tuple(z['integer_periods'])not in primary]
print('sectors',len(sectors),'global end',float(end),'80 gap min',float(min(QQ(z['endpoint_min'])for z in gaps)),'outside min',min(outside,default=QQ(1)),flush=True)
assert all(QQ(z['endpoint_min'])>0 for z in gaps) and all(x>0 for x in outside)
U=u;V=vector(P,[P(z)for z in old['scaled324']]);Gram=matrix(P,[[U*U,U*V],[U*V,V*V]]);cm=matrix(P,[[0,1,1,1],[1,0,U*U,V*V],[1,U*U,0,(U-V)*(U-V)],[1,V*V,(U-V)*(U-V),0]]);assert cm.det()==-4*Gram.det();assert (U-V)*(U-V)!=0
sys.path.insert(0,'apoly');import theory345_overlap as C
verts=list(product(range(3),repeat=4));axes=list(combinations(range(4),3));st=[]
for a in verts:
 perm=[0]*324
 for vv in verts:
  ww=tuple((vv[i]+a[i])%3 for i in range(4))
  for I in axes:perm[C._address(vv,I)]=C._address(ww,I)
 st.append({'translation':a,'weight_preserving':all(w[perm[i]]==w[i]for i in range(324)),'fixes_branch':all(u[perm[i]]*w[perm[i]]==u[i]*w[i]for i in range(324)),'fixes_active_face':{(perm[i],sg)for i,sg in act}==set(act)})
out={'schema':'Theory408OriginalWork2H6Successor-v1','KKT_interval':list(map(str,[lo,hi])),'global_interval':list(map(str,[lo,end])),'radius':str(R),'integer_periods':list(map(int,n)),'full85_periods':list(map(str,period)),'active_bounds':act,'scaled324':list(map(str,u)),'full324':list(map(str,[u[i]*w[i]for i in range(324)])),'endpoint_multipliers':[list(map(str,l0)),list(map(str,l1))],'energy':str(E),'sector_count':len(sectors),'all_sector_duals':cert,'all80_secondary_gaps':gaps,'outside_primary_sector_count':len(outside),'outside_primary_min_gap':str(min(outside)) if outside else None,'new_primal_events':[[i,sg]for i in free for sg in[-1,1]if (R-sg*u[i])(hi)==0],'zero_active_multipliers':[[i,sg]for i,sg in act if g[i](hi)==0],'ordered_Gram':[[str(x)for x in row]for row in Gram.rows()],'CM':str(cm.det()),'wall_squared_branch_difference':str((U-V)*(U-V)),'all81_deck_stabilizers':st,'proof_guards':['Exact original weighted324-cochain objective and all85marks retained.','KKT plus complete integer radius bounds and80strict secondary energy supports proves unique minimizer only on saved global interval.','Point/face stabilizers tested only on81 deck translations, not an asserted full automorphism group.','No physical clock, compact Hodge class, or cable domain identification follows.'],'automatic_promotions':0}
(D/'work2-next-branch-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE',flush=True)
