from pathlib import Path
from fractions import Fraction as Q
import json,gzip,time
from sage.all import matrix,vector,QQ
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);M,C,cycles,cochain,A,Ar,rows=[ns[k]for k in('M','C','cycles','cochain','A','Ar','rows')];w=[Q(1)+Q(i%3,5)for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
old=json.load(gzip.open('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz','rt'))['points'];out=[];cache={}
for da in[Q(-1,100000),Q(1,100000)]:
 for eta in[Q(-1,10000),Q(0),Q(1,10000)]:
  a=Q(113,250)+da;b=(83-48*a)/131+eta;r=M['solve'](cochain(a,b),sector_budget=2000,node_budget=500000,weights=w,allow_ppl=True);R=QQ(r['feasible_radius']);mins=[x for x in r['solved_sectors']if QQ(x['radius'])==R];ref=old[[-1,0,1].index((eta>0)-(eta<0))];by={tuple(z['integer_periods']):z for z in ref['sector_metrics']};mm=[]
  print('point',da,eta,R,len(mins),flush=True)
  for zz in mins:
   nn=tuple(zz['integer_periods']);prior=by[nn];act=tuple(tuple(v)for v in prior['active_bounds']);free=[i for i in range(324)if i not in {i for i,_ in act}]
   if act not in cache:
    BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);inv=(T*T.transpose()).inverse();cache[act]=(free,ind,T,inv)
   free,ind,T,inv=cache[act];bp=vector(QQ,[QQ(r['periods'][i])-nn[i]for i in rows]);ba=bp-sum((B.column(i)*sg*R for i,sg in act),vector(QQ,B.nrows()));uold=vector(QQ,prior['scaled_minimizer']);baold=B*uold-sum((B.column(i)*uold[i]for i,sg in act),vector(QQ,B.nrows()));delta=vector(QQ,[ba[i]-baold[i]for i in ind]);uf=vector(QQ,[uold[i]for i in free])+T.transpose()*inv*delta;u=vector(QQ,324)
   for i,sg in act:u[i]=sg*R
   for i,v in zip(free,uf):u[i]=v
   lv=vector(QQ,prior['equality_multipliers']);dd=-2*inv*delta
   for i,v in zip(ind,dd):lv[i]+=v
   grad=2*u+B.transpose()*lv
   if not(B*u==bp and max(abs(v)for v in u)<=R and all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)):
    new=ns['metric']([Q(p)-n for p,n in zip(r['periods'],nn)],w,R,{i:Q(v)for i,v in zz['primal']});u=vector(QQ,new['scaled_minimizer']);lv=vector(QQ,new['equality_multipliers']);act=new['active_bounds']
   mm.append({'integer_periods':nn,'scaled_minimizer':list(map(str,u)),'energy':str(u*u),'active_bounds':act,'equality_multipliers':list(map(str,lv)),'KKT_exact':True,'all85_rows_verified':A*vector(QQ,[u[i]*QQ(w[i])for i in range(324)])==vector(QQ,[QQ(p)-n for p,n in zip(r['periods'],nn)])})
  out.append({'da':str(da),'eta':str(eta),'a':str(a),'b':str(b),'radius':r,'sector_metrics':mm,'best_indices':[k for k,z in enumerate(mm)if QQ(z['energy'])==min(QQ(y['energy'])for y in mm)]});(D/'work2-neighbourhood-samples-v2.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory388Work2NeighbourhoodSamples-v2','method':'Changed rhs, exact oldactive-set sensitivity, freshglobalradius and KKT for everynewsector; no trustreplay','points':out,'automatic_promotions':0}).encode(),mtime=0))
