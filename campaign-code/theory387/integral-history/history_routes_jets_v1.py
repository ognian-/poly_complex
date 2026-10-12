from pathlib import Path
from fractions import Fraction as Q
from collections import Counter,defaultdict
from itertools import combinations,product
import runpy,json,gzip,copy
import sympy as S
D=Path(__file__).resolve().parent;L=runpy.run_path('campaign-code/theory386/integral-history/initialized_product_law_v1.py');V=L['V'];M=L['M'];p=Q(3,7);event=[[0,1],[2,0]]
laws=[];collision=None
for n in range(1,25):
 law=L['execute']({'schema':'InfiniteRecorderCylinderInput-v1','probability':[3,7],'steps':n,'event':event});assert Q(law['event_mass'])==Q(12,49)
 ss=law['terminal_cylinders']
 def nextlaw(s):
  if s['control']=='S:h':return {'S:h':'1'}
  k=s['head'];known=s['work'].get(k,s['initial'].get(k));out=defaultdict(Q)
  for bit,mass in ([(known,Q(1))]if known is not None else[(0,1-p),(1,p)]):
   t=V['transition'](M,s['control'],[str(bit),s['history'].get(k,'E'),s['marks'].get(k,0)]);out[t['control']]+=mass
  return {a:str(b)for a,b in out.items()}
 for i,s in enumerate(ss):
  for j,t in enumerate(ss[:i]):
   if s['control']==t['control']and nextlaw(s)!=nextlaw(t)and collision is None:collision={'time':n,'first':j,'second':i,'common_control':s['control'],'next_laws':[nextlaw(t),nextlaw(s)],'cylinders':[t,s]}
 if n in(12,18,24):laws.append(law)
assert collision
# Four changed literal attained physical branches from initial event, with one representative of every route prefix.
*_,symbols,digits,controls=V['machine'](M);B=2*len(symbols)+1;kap=Q(1,32*len(controls));centres={c:Q(1,8)+2*i*kap for i,c in enumerate(c for c in controls if c!='S:h')}|{'S:h':Q(3,4)}
blank=('0','E',0);tail=Q(digits[blank],B-1)
def code(seq):
 a=tail
 for s in reversed(seq):a=(digits[s]+a)/B
 return a
T={0:('1','E',0),2:('0','P',0)};head=0;control='S:p';states=[];branches=[]
for step in range(5):
 left=[T.get(k,blank)for k in range(head-1,-12,-1)];right=[T.get(k,blank)for k in range(head,15)];u,v=code(left),code(right);phys=(centres[control]+kap*u,Q(3,8)+kap*v);s=T.get(head,blank)
 states.append({'step':step,'control':control,'head':head,'physical':list(map(str,phys)),'work_history_marks':{str(k):list(v)for k,v in T.items()}})
 if step==4:break
 tr=V['transition'](M,control,list(s));l=digits[T.get(head-1,blank)];a=digits[s];b=digits[tuple(tr['symbol'])];d=tr['direction'];alpha=Q(B)**(-d)
 if d==1:beta,gamma=Q(b,B),-a
 elif d==0:beta,gamma=0,Q(b-a,B)
 else:beta,gamma=-l,Q(l,B)+Q(b-a,B*B)
 bx=centres[tr['control']]-alpha*centres[control]+kap*beta;by=Q(3,8)*(1-1/alpha)+kap*gamma
 branches.append({'rule':tr['rule'],'from':control,'to':tr['control'],'affine':list(map(str,[alpha,bx,1/alpha,by]))});T[head]=tuple(tr['symbol']);head+=d;control=tr['control']
src=[tuple(map(Q,z['physical']))for z in states[:4]];dst=[tuple(map(Q,z['physical']))for z in states[1:]];assert len(set(src))==len(set(dst))==4
for a,b,br in zip(src,dst,branches):
 c,x,e,y=map(Q,br['affine']);assert(c*a[0]+x,e*a[1]+y)==b
# Exact simultaneous route clearance using the actual four source/target states.
def dist2(a,b,c):
 v=[b[i]-a[i]for i in(0,1)];w=[c[i]-a[i]for i in(0,1)];den=sum(x*x for x in v);t=max(Q(0),min(Q(1),sum(x*y for x,y in zip(v,w))/den))if den else 0
 return sum((a[i]+t*v[i]-c[i])**2 for i in(0,1))
positions=src[:];parks=[(Q(2+i),Q(3))for i in range(4)];routes=[];clear=[]
for phase in('park','target'):
 for i in range(4):
  a=positions[i];b=parks[i]if phase=='park'else dst[i];obs=[x for j,x in enumerate(positions)if j!=i]
  for k in range(1,201):
   w=(Q(k,11),Q(5+k,3));ds=[dist2(x,y,z)for x,y in((a,w),(w,b))for z in obs]
   if min(ds)>0:break
  else:raise ArithmeticError('No route within200waypoints')
  routes.append({'phase':phase,'branch':i,'path':[list(map(str,x))for x in(a,w,b)],'obstacles':[list(map(str,x))for x in obs],'min_squared_clearance':str(min(ds))});clear+=ds;positions[i]=b
radius=min(Q(1),min(clear))/(200*B);assert all((20*B*radius)**2<z for z in clear)
# New chart overlap has cubic third derivative absent in quadratic prior.
z,w=S.symbols('z w',real=True);phi=S.Matrix([z,w+z**3]);inv=S.Matrix([z,w-z**3]);J=phi.jacobian([z,w]);Ji=inv.jacobian([z,w]);assert J*Ji==S.eye(2)
v1,v2,a1,a2,b1,b2=S.symbols('v1 v2 a1 a2 b1 b2');v=S.Matrix([v1,v2]);a=S.Matrix([a1,a2]);b=S.Matrix([b1,b2]);Vv=J*v;Aa=J*a+S.Matrix([0,6*z*v1**2]);Bb=J*b+S.Matrix([0,18*z*v1*a1+6*v1**3]);
# Symbolic independent t-jet expansion verifies full coefficients.
t=S.symbols('t');curve={z:z+t*v1+t*t*a1/2+t**3*b1/6,w:w+t*v2+t*t*a2/2+t**3*b2/6};expanded=phi.subs(curve,simultaneous=True);assert S.simplify(S.diff(expanded,t,3).subs(t,0)-Bb)==S.zeros(2,1)
g=Ji.T*Ji;assert S.simplify(g.det())==1;wrong=J.T*J;assert wrong!=g
W=v1*a2-v2*a1;F=S.Matrix([v1*(v1*b2-v2*b1)-3*a1*W,v2*(v1*b2-v2*b1)-3*a2*W]);fsub=dict(zip((v1,v2,a1,a2,b1,b2),list(Vv)+list(Aa)+list(Bb)));full=F.subs(fsub,simultaneous=True).applyfunc(S.expand);lower=(full-J*F).applyfunc(S.expand);assert all(not(x.free_symbols&{b1,b2})for x in lower)
# Source graph fine-law mechanism on a new degree-count family, full exact enumeration.
inside=[list(combinations(range(3*i,3*i+3),2))for i in(0,1)];cross=list(product(range(3),range(3,6)));fine={}
for A in combinations(inside[0],2):
 for B0 in combinations(inside[1],1):
  for C0 in combinations(cross,4):
   es=list(A)+list(B0)+list(C0);deg=[[0,0]for _ in range(6)]
   for i,j in es:deg[i][j//3]+=1;deg[j][i//3]+=1
   sig=tuple(tuple(x)for x in deg);nxt=tuple(0 if x>y else 1 if y>x else i//3 for i,(x,y)in enumerate(deg));fine.setdefault(sig,Counter())[nxt]+=1
assert all(len(d)==1 for d in fine.values());graphlaws=[]
for sig,dist in sorted(fine.items()):graphlaws.append({'degree_profile':sig,'graph_count':sum(dist.values()),'next_partitions':[{'partition':k,'count':v}for k,v in dist.items()]})
partitions={tuple(x['next_partitions'][0]['partition'])for x in graphlaws};assert len(partitions)>1
# The original prescribed force remains a parameter, rather than being selected to cancel residual.
x,y,nu,aa,ad,cxd,cyd,cxdd,cydd,fx,fy=S.symbols('x y nu a adot cxd cyd cxdd cydd fx fy');vel=S.Matrix([cxd+aa*x,cyd-aa*y]);acc=S.Matrix([cxdd+(ad+aa**2)*x,cydd+(-ad+aa**2)*y]);rho=1+x;weightedlap=S.Matrix([aa/(1+x),0]);res=acc-nu*weightedlap-S.Matrix([fx,fy]);assert res.subs({aa:1,ad:0,cxd:0,cyd:0,cxdd:0,cydd:0,nu:1,fx:0,fy:0,x:0,y:0})==S.Matrix([-1,0])
out={'schema':'Theory387FourthRouteLawAndCubicJets-v1','probability':'3/7','common_event':event,'event_mass':'12/49','initialized_laws':laws,'coarse_nonlumping_collision':collision,'actual_four_branch_states':states,'actual_four_branches':branches,'route_clearances':routes,'common_radius':str(radius),'simultaneous_routing':'Eight temporally separated smooth Hamiltonian parking/target routes; common radius accounts for B stretching. One deterministic measurable choice on the union of retained cylinder branches; overlaps between successive prefix times remain tagged by time/history.','source_graph_application':{'initial_colours':[0,0,0,1,1,1],'within_edge_counts':[2,1],'cross_edges':4,'graphs':sum(r['graph_count']for r in graphlaws),'fine_laws':graphlaws,'distinct_next_partitions':len(partitions),'coarse_fibre_average':'All graphs have same edge count7 so conditional Bernoulli(p) weights are uniform for every0<p<1. Fine profile determines next partition; average uses graph multiplicities, not uniform profiles.'},'ruled_charts':{'carrier':'Existing ruled S=P(O+L) over E_q on common local line frame, corrected base Uprime -1/64<Re z<9/64, |Im z|<q/4','chart1':'(z,w)->(z,w+z^2)','chart2':'(z,w)->(z,w+z^2+z^3)','transition':list(map(str,phi)),'inverse':list(map(str,inv)),'J':str(J),'inverse_J':str(Ji),'first_jet':list(map(str,Vv)),'second_jet':list(map(str,Aa)),'third_jet':list(map(str,Bb)),'cotangent_metric_in_second_chart':str(g),'density_sqrt_det':'1','weight5_full':list(map(str,full)),'weight5_lower':list(map(str,lower)),'contravariant_tangent':'J','covariant_cotangent':'J inverse transpose','law':'i_*mu_{n+1}=Phi_*i_*mu_n on each literal affine branch with full retained history, composed with chart transitions; initialized law remains singular to ambient Kahler volume.','first_missing_original_global_operand':'Specified original metric tensor/period map and prescribed forcing core on same domain; no global ruled automorphism or original95 identification.'},'weighted_prescribed_force':{'density':'1+x','uncut_velocity':list(map(str,vel)),'weighted_Laplacian_componentwise':list(map(str,weightedlap)),'pressure':'0 in displayed hostile only; general grad(p)/rho must be added','residual':list(map(str,res)),'zero_force_hostile_at_origin':[-1,0],'cutoff_terms':'For actual chi H velocity X_(chi H), residual retains dt X_(chi H)+(X_(chi H) dot grad)X_(chi H)-nu rho^-1 div(rho grad X_(chi H))+rho^-1 grad(p)-f_original. All chi first through third spatial and time derivatives remain; flat time cutoffs give zero temporal seam jumps.','actual_original_force_supplied':False},'automatic_promotions':0}
(D/'fourth-route-law-jets-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=str).encode(),mtime=0));print('four routes, event12/49, graphs',out['source_graph_application']['graphs'],'jet third correction',Bb,'collision',collision['time'])
