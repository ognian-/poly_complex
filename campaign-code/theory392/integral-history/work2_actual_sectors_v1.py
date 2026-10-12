"""Changed primary sector enumeration and exact adjacent QP active sets."""
from pathlib import Path
from fractions import Fraction as Q
from sage.all import matrix,vector,QQ
import json,gzip,time
D=Path(__file__).parent
text=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':__file__};exec(text[:text.index('out=[]')],ns)
exec(text[text.index('def metric('):text.index('out=[]')].replace('1e-7','1e-10').replace("'ftol':1e-12","'ftol':1e-14"),ns)
M,C,cycles,cochain,A,Ar,rows=[ns[k]for k in('M','C','cycles','cochain','A','Ar','rows')]
w=[Q(1)+Q(i%3,5)for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
old=json.load(gzip.open('campaign-code/theory388/integral-history/work2-neighbourhood-samples-v2.json.gz','rt'))['points'][4]
by={tuple(z['integer_periods']):z for z in old['sector_metrics']}
previous=json.load(open('campaign-code/theory389/integral-history/work2-active-continuation-v1.json'))
assert QQ(previous['inherited105_sector_KKT_interval_right'])<14
out=[];cache={}
for parameter in [281,282]:
 a=Q(113,250)+Q(parameter,100000);b=(83-48*a)/131
 r=M['solve'](cochain(a,b),sector_budget=2500,node_budget=600000,weights=w,allow_ppl=True)
 (D/('work2-primary-t'+str(parameter)+'-v1.json.gz')).write_bytes(gzip.compress(json.dumps(r).encode(),mtime=0))
 R=QQ(r['feasible_radius']);mins=[x for x in r['solved_sectors']if QQ(x['radius'])==R]
 print('t',parameter,'global_status',r['status'],'R',R,'sectors',len(mins),flush=True)
 mm=[]
 for zz in mins:
  nn=tuple(zz['integer_periods']);prior=by.get(nn);new=None
  if prior is not None:
   act=tuple(tuple(v)for v in prior['active_bounds']);free=[i for i in range(324)if i not in {i for i,_ in act}]
   if act not in cache:
    BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);inv=(T*T.transpose()).inverse();cache[act]=(free,ind,T,inv)
   free,ind,T,inv=cache[act];bp=vector(QQ,[QQ(r['periods'][i])-nn[i]for i in rows]);ba=bp-sum((B.column(i)*sg*R for i,sg in act),vector(QQ,B.nrows()))
   uold=vector(QQ,prior['scaled_minimizer']);baold=B*uold-sum((B.column(i)*uold[i]for i,sg in act),vector(QQ,B.nrows()))
   delta=vector(QQ,[ba[i]-baold[i]for i in ind]);uf=vector(QQ,[uold[i]for i in free])+T.transpose()*inv*delta;u=vector(QQ,324)
   for i,sg in act:u[i]=sg*R
   for i,v in zip(free,uf):u[i]=v
   lv=vector(QQ,prior['equality_multipliers']);dd=-2*inv*delta
   for i,v in zip(ind,dd):lv[i]+=v
   grad=2*u+B.transpose()*lv
   okay=B*u==bp and max(abs(v)for v in u)<=R and all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)
  else:okay=False
  if not okay:
   start={i:Q(v)*w[i]for i,v in enumerate(prior['scaled_minimizer'])} if prior else {i:Q(v)for i,v in zz['primal']}
   new=ns['metric']([Q(p)-n for p,n in zip(r['periods'],nn)],w,R,start)
   u=vector(QQ,new['scaled_minimizer']);lv=vector(QQ,new['equality_multipliers']);act=new['active_bounds']
   print('new active',parameter,'sector',list(by).index(nn)if nn in by else 'new','bounds',len(act),flush=True)
  mm.append(dict(integer_periods=nn,scaled_minimizer=list(map(str,u)),energy=str(u*u),active_bounds=act,equality_multipliers=list(map(str,lv)),KKT_exact=True,changed_active_set=not okay,all85_rows_verified=A*vector(QQ,[u[i]*QQ(w[i])for i in range(324)])==vector(QQ,[QQ(p)-n for p,n in zip(r['periods'],nn)])))
 best=min(QQ(x['energy'])for x in mm)
 out.append(dict(t=parameter,a=str(a),b=str(b),radius=r,sector_metrics=mm,new_primary_sectors=[list(n)for n in set(tuple(x['integer_periods'])for x in mm)-set(by)],lost_primary_sectors=[list(n)for n in set(by)-set(tuple(x['integer_periods'])for x in mm)],best_indices=[i for i,x in enumerate(mm)if QQ(x['energy'])==best],best_energy=str(best)))
 (D/'work2-pivot-samples-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory392Work2PivotSamples-v1',points=out,first_old_failure=previous['first_losing_certificate'],method='Fresh original-sector primary enumeration; exact KKT for every changed QP; numerical proposals never establish acceptance.',automatic_promotions=0)).encode(),mtime=0))
