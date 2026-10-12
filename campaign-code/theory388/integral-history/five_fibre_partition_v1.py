from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import runpy,json,gzip,copy
D=Path(__file__).parent;L=runpy.run_path('campaign-code/theory386/integral-history/initialized_product_law_v1.py');V,M=L['V'],L['M'];p=Q(4,9);z=L['execute']({'schema':'InfiniteRecorderCylinderInput-v1','probability':[4,9],'steps':6,'event':[[0,1],[2,0]]});ss=z['terminal_cylinders'];assert len(ss)==4;split=ss.pop(0);assert -1 not in split['initial']
for a,m in[(0,1-p),(1,p)]:
 t=copy.deepcopy(split);t['initial'][-1]=a;t['mass']=str(Q(t['mass'])*m);ss.append(t)
assert len(ss)==5 and sum(Q(s['mass'])for s in ss)==Q(20,81)
*_,symbols,digits,controls=V['machine'](M);B=2*len(symbols)+1;kap=Q(1,32*len(controls));centres={c:Q(1,8)+2*i*kap for i,c in enumerate(c for c in controls if c!='S:h')}|{'S:h':Q(3,4)};blank=('0','E',0);tail=Q(digits[blank],B-1)
def code(seq):
 a=tail
 for sym in reversed(seq):a=(digits[sym]+a)/B
 return a
def phys(T,head,control):
 u=code([T.get(k,blank)for k in range(head-1,-20,-1)]);v=code([T.get(k,blank)for k in range(head,20)]);return(centres[control]+kap*u,Q(3,8)+kap*v)
rows=[];src=[];dst=[]
for s in ss:
 T={k:(str(s['work'].get(k,s['initial'].get(k,0))),s['history'].get(k,'E'),s['marks'].get(k,0))for k in set(s['work'])|set(s['initial'])|set(s['history'])|set(s['marks'])};head=s['head'];control=s['control'];q=phys(T,head,control);tr=V['transition'](M,control,list(T.get(head,blank)));T[head]=tuple(tr['symbol']);qq=phys(T,head+tr['direction'],tr['control']);src.append(q);dst.append(qq);rows.append({'initial_cylinder':s['initial'],'unconditional_mass':s['mass'],'conditional_mass':str(Q(s['mass'])/Q(20,81)),'common_coarse':control,'fine_state':s,'conditional_next_control':{tr['control']:'1'},'source_representative':list(map(str,q)),'target_representative':list(map(str,qq)),'literal_rule':tr})
assert len(set(src))==len(set(dst))==5 and len({r['common_coarse']for r in rows})==1 and len({next(iter(r['conditional_next_control']))for r in rows})==2
# Samefinepartitiondefinesonepiecewisemeasurableselector; physicalneighborhoodsinjective representative routing.
def d2(a,b,c):
 v=[b[i]-a[i]for i in[0,1]];w=[c[i]-a[i]for i in[0,1]];den=sum(t*t for t in v);t=max(Q(0),min(Q(1),sum(x*y for x,y in zip(v,w))/den))if den else Q(0)
 return sum((a[i]+t*v[i]-c[i])**2 for i in[0,1])
pos=src[:];parks=[(Q(i+3),Q(5))for i in range(5)];routes=[]
for phase in['park','target']:
 for i in range(5):
  a=pos[i];b=parks[i]if phase=='park'else dst[i];obs=[p for j,p in enumerate(pos)if j!=i]
  for k in range(1,501):
   mid=(Q(k,17),Q(k+11,7));c=min(d2(x,y,z)for x,y in[(a,mid),(mid,b)]for z in obs)
   if c>0:break
  assert c>0;routes.append({'phase':phase,'fibre':i,'path':[list(map(str,p))for p in[a,mid,b]],'squared_clearance':str(c)});pos[i]=b
rad=min(Q(1),min(Q(r['squared_clearance'])for r in routes))/(500*B);assert all((40*B*rad)**2<Q(r['squared_clearance'])for r in routes)
coarse=defaultdict(Q)
for r in rows:coarse[next(iter(r['conditional_next_control']))]+=Q(r['conditional_mass'])
(D/'five-fibre-partition-v1.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory388FiveFineFibrePartition-v1','time':6,'event_mass':'20/81','five_disjoint_cylinders':rows,'coarse_mixture':{k:str(v)for k,v in coarse.items()},'deterministic_measurable_selection':'On each offivecylinders chooseitsliteralrecorderbranch; partitionisdisjointandcoverstheoriginalevent. Acoarseselectioncannotmatchbothdelta-nextlaws.','routes':routes,'common_radius':str(rad),'whole_cylinder_physical_guard':'Displayedrationalblank-tailpointsareattainedrepresentatives. Shrinkcylindercodesbyfixingfiniteextraodd-digitprefixestofitthesecommondisjointneighborhoods; tailerror<=B^-L. Fulloriginalunrestrictedcylindercannotbeclaimedinsideonechosenball.','third_jet_bound_ref':'history-jets-v1.json.gz#third_jet_bound','automatic_promotions':0},default=str).encode(),mtime=0));print('fivefibrepartition, coarsemix',dict(coarse),'10routinglegs')
