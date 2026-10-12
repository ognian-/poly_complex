from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import runpy,json,gzip,copy,sympy as S
D=Path(__file__).parent;L=runpy.run_path('campaign-code/theory386/integral-history/initialized_product_law_v1.py');V,M=L['V'],L['M'];p=Q(4,9);event=[[0,1],[2,0]];law=L['execute']({'schema':'InfiniteRecorderCylinderInput-v1','probability':[4,9],'steps':24,'event':event});assert Q(law['event_mass'])==Q(20,81)
def nextlaw(st):
 if st['control']=='S:h':return {'S:h':'1'}
 k=st['head'];a=st['work'].get(k,st['initial'].get(k));d=defaultdict(Q)
 for a,m in([(a,Q(1))]if a is not None else[(0,1-p),(1,p)]):
  t=V['transition'](M,st['control'],[str(a),st['history'].get(k,'E'),st['marks'].get(k,0)]);d[t['control']]+=m
 return{a:str(m)for a,m in sorted(d.items())}
collision=None
for n in range(1,25):
 li=L['execute']({'schema':'InfiniteRecorderCylinderInput-v1','probability':[4,9],'steps':n,'event':event});ss=li['terminal_cylinders']
 for i,s in enumerate(ss):
  for t in ss[:i]:
   if s['control']==t['control'] and nextlaw(s)!=nextlaw(t):collision={'time':n,'states':[t,s],'laws':[nextlaw(t),nextlaw(s)]};break
  if collision:break
 if collision:break
assert collision
# Five literal consecutive reached affine branches, full native states and invertibility.
*_,symbols,digits,controls=V['machine'](M);rad=2*len(symbols)+1;kap=Q(1,32*len(controls));centres={c:Q(1,8)+2*i*kap for i,c in enumerate(c for c in controls if c!='S:h')}|{'S:h':Q(3,4)};blank=('0','E',0);tail=Q(digits[blank],rad-1)
def code(seq):
 a=tail
 for sym in reversed(seq):a=(digits[sym]+a)/rad
 return a
T={0:('1','E',0),2:('0','P',0)};head=0;control='S:p';states=[];branches=[]
for step in range(6):
 u,v=code([T.get(k,blank)for k in range(head-1,-14,-1)]),code([T.get(k,blank)for k in range(head,17)]);phys=(centres[control]+kap*u,Q(3,8)+kap*v);states.append({'step':step,'control':control,'head':head,'tape':dict(T),'physical':list(map(str,phys))})
 if step==5:break
 old=T.get(head,blank);tr=V['transition'](M,control,list(old));l=digits[T.get(head-1,blank)];a,b=digits[old],digits[tuple(tr['symbol'])];d=tr['direction'];al=Q(rad)**(-d)
 if d==1:be,ga=Q(b,rad),-a
 elif d==0:be,ga=0,Q(b-a,rad)
 else:be,ga=-l,Q(l,rad)+Q(b-a,rad*rad)
 bx=centres[tr['control']]-al*centres[control]+kap*be;by=Q(3,8)*(1-1/al)+kap*ga
 branches.append({'step':step,'rule':tr['rule'],'old_position':head,'discarded_symbol':old,'source_control':control,'target_control':tr['control'],'direction':d,'affine':list(map(str,[al,bx,1/al,by]))});T[head]=tuple(tr['symbol']);head+=d;control=tr['control']
for a,b,br in zip(states,states[1:],branches):
 aa,bb,cc,dd=map(Q,br['affine']);x,y=map(Q,a['physical']);assert[aa*x+bb,cc*y+dd]==list(map(Q,b['physical']))
# A literal fold is the native transition with old-position/status symbol adjoined, with exactinverse.
recover=[]
for st,st1,br in zip(states,states[1:],branches):
 tt=dict(st1['tape']);tt[br['old_position']]=tuple(br['discarded_symbol']);expected=dict(st['tape']);tt={k:v for k,v in tt.items()if v!=blank};expected={k:v for k,v in expected.items()if v!=blank};assert tt==expected and st1['head']-br['direction']==st['head'];recover.append(True)
# Five disjoint movingpoints with ten sequential parking/target phases.
src=[tuple(map(Q,s['physical']))for s in states[:5]];dst=[tuple(map(Q,s['physical']))for s in states[1:]];assert len(set(src))==len(set(dst))==5
positions=src[:];parks=[(Q(i+2),Q(4))for i in range(5)];routes=[]
def d2(a,b,c):
 v=[b[i]-a[i]for i in[0,1]];w=[c[i]-a[i]for i in[0,1]];den=sum(t*t for t in v);t=max(Q(0),min(Q(1),sum(x*y for x,y in zip(v,w))/den))if den else 0
 return sum((a[i]+t*v[i]-c[i])**2 for i in[0,1])
for phase in['park','target']:
 for i in range(5):
  a=positions[i];b=parks[i]if phase=='park'else dst[i];obs=[p for j,p in enumerate(positions)if j!=i]
  for k in range(1,501):
   mid=(Q(k,13),Q(k+7,5));clear=min(d2(x,y,z)for x,y in[(a,mid),(mid,b)]for z in obs)
   if clear>0:break
  assert clear>0;routes.append({'phase':phase,'branch':i,'path':[list(map(str,p))for p in[a,mid,b]],'squared_clearance':str(clear)});positions[i]=b
r=min(Q(1),min(Q(z['squared_clearance'])for z in routes))/(500*rad);assert all((40*rad*r)**2<Q(z['squared_clearance'])for z in routes)
# Exact thirdjetof reciprocal after cubic overlap. Use formal Taylor to checkcocycle.
z,w,t=S.symbols('z w t',nonzero=True);vv=S.symbols('v0:2');aa=S.symbols('a0:2');bb=S.symbols('b0:2');coords=S.Matrix([z,w]);phi=S.Matrix([z,w+z**3]);F=S.Matrix([z,1/(w+z**3)]);J=F.jacobian(coords);jets=[]
curve={z:z+t*vv[0]+t*t*aa[0]/2+t**3*bb[0]/6,w:w+t*vv[1]+t*t*aa[1]/2+t**3*bb[1]/6}
for k in[1,2,3]:jets.append(S.diff(F.subs(curve,simultaneous=True),t,k).subs(t,0).applyfunc(S.factor))
q=w+z**3;q1=vv[1]+3*z*z*vv[0];q2=aa[1]+3*z*z*aa[0]+6*z*vv[0]**2;q3=bb[1]+3*z*z*bb[0]+18*z*vv[0]*aa[0]+6*vv[0]**3
assert S.simplify(jets[2][1]-(-q3/q**2+6*q1*q2/q**3-6*q1**3/q**4))==0
root=json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'));H3=S.Matrix(root['normalized_period_tensor']);H=H3[:2,:2];Ji=J.inv();g=(Ji.T*H*Ji).applyfunc(S.factor);assert S.simplify(g.det()-H.det()*q**4)==0
# Fixed force test: actual original ledger supplies no original prescribed force, so choose expressly hostile0, neveridentifywith original.
x,y,time,nu=S.symbols('x y time nu',real=True);chi=(1-x*x-y*y)**4;Hham=x*y*chi;vel=S.Matrix([S.diff(Hham,y),-S.diff(Hham,x)]);rho=1+x;acc=vel.jacobian([x,y])*vel;lap=S.Matrix([sum(S.diff(rho*S.diff(u,c),c)for c in[x,y])/rho for u in vel]);res=(acc-nu*lap).applyfunc(S.factor);div=S.diff(rho*vel[0],x)+S.diff(rho*vel[1],y);assert S.simplify(div-vel[0])==0
momentum=(rho*acc-nu*rho*lap).applyfunc(S.factor);energy=S.factor((vel.dot(momentum)));respoint=[S.factor(v.subs({x:S.Rational(1,4),y:S.Rational(1,5),nu:1}))for v in res];assert any(v!=0 for v in respoint)
out={'schema':'Theory388FiveHistoryReciprocalJets-v1','event_mass':'20/81','initialized_law':law,'collision':collision,'five_states':states,'five_branches':branches,'native_fold_inverse_checks':recover,'retained_fold_state':'control,old_position,discarded_symbol(work/history/mark),direction; restoringall fieldsis injective','routes':routes,'common_radius':str(r),'third_jet_bound':'On |z|,|w|,|v|,|a|,|b|<=M, |w+z³|>=eps: |q1|<=(1+3M²)M=A1, |q2|<=(1+3M²)M+6M³=A2, |q3|<=(1+3M²)M+18M³+6M³=A3; reciprocalthird<=A3/eps²+6A1A2/eps³+6A1³/eps⁴. Ten finite routes have a common positiveclearance and finite smooth bumpderivative constants; noinfinite routingclaim.','reciprocal_cubic':{'map':list(map(str,F)),'J':str(J),'full_jets':[list(map(str,v))for v in jets],'literal_original_metric_input':'campaign-code/theory387/root/native-cell-metric-v1.json#normalized_period_tensor top-left2x2','pull_covariant_tensor':str(g),'determinant':str(S.factor(g.det())),'local_domain':'w+z³!=0; inverseF(z,u)=(z,1/u-z³)','period_obstruction':'F(z+1,w)-F(z,w) has reciprocalsecondcomponent1/(w+(z+1)³)-1/(w+z³), nonconstant; itdoesnot descendto originalperiod translation without an additionalcocycle.'},'fixed_force_seam':{'original_force_found':False,'hostile_force':'0 declared independently ofvelocity; notoriginal','hamiltonian':str(Hham),'velocity':list(map(str,vel)),'weighted_divergence':str(S.factor(div)),'momentum_all_terms':list(map(str,momentum)),'pressure_term':'addgradp withoutchoosingpfromsolution','viscosity':list(map(str,lap)),'energy_residual':str(energy),'nonzero_residual_at_1_4_1_5':list(map(str,respoint)),'seam':'chi=(1-r²)^4 hasjetsorder<=3zeroat r=1, extendby0 C3; velocityC2and PDEviscousseamcontinuous. Timebumpflat endpointsneededfor concatenation.','missing_original':'Fixedoriginalforce,density,pressure,core,metric on sameglobalcarrier notsupplied; exact hostile rejects blanketvolume-toPDE inference.'},'automatic_promotions':0}
(D/'history-jets-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=str).encode(),mtime=0));print('5routes10legs, nativeinverse5, collision',collision['time'],'mass20/81')
