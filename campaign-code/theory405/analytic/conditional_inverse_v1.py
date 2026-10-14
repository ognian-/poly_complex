"""Actual geometric inverse-Rosenblatt boxes and original product-event bridge."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory404/analytic/rosenblatt_v1.py').read_text();ns={'__file__':str(D/'conditional_inverse_v1.py')};exec(src[:src.index('rows=[]')],ns)
R,B,integ=[ns[k]for k in ['R','B','integ']]
def inverse(us):
 fixed=[];rows=[]
 for j,u in enumerate(us):
  lo,hi=QQ(0),QQ(1);probes=0
  for step in range(25):
   mid=(lo+hi)/2
   val=integ(fixed,[(QQ(0),mid)]+[(QQ(0),QQ(1))]*(2-j),N=5)/integ(fixed,[(QQ(0),QQ(1))]*(3-j),N=5);probes+=1
   if val.upper()<u:lo=mid
   elif val.lower()>u:hi=mid
   else:
    # Every conditional derivative lies in [1/B,B]. This gives a valid
    # interval Newton enclosure even when earlier coordinates are interval boxes.
    dif=R(u)-val
    if dif.lower()>=0:corr=dif*R(1/B.upper(),B.upper())
    elif dif.upper()<=0:corr=dif*R(1/B.upper(),B.upper())
    else:corr=dif*B
    nlo=max(lo,(R(mid)+corr).lower().exact_rational());nhi=min(hi,(R(mid)+corr).upper().exact_rational())
    if nhi-nlo>=hi-lo:break
    lo,hi=nlo,nhi
   if hi-lo<QQ(1)/10**8:break
  assert lo<hi and hi-lo<QQ(1)/1000
  fixed.append(R(lo,hi));rows.append(dict(coordinate=j,target=str(u),inverse_box=list(map(str,[lo,hi])),interval_CDF_probes=probes,retained_previous_boxes=True))
 return rows
def beta_inverse(u,kind):
 lo,hi=QQ(0),QQ(1)
 f=(lambda x:6*x**5-15*x**4+10*x**3)if kind==33 else(lambda x:3*x*x-2*x**3)
 for _ in range(70):
  m=(lo+hi)/2
  if f(m)<u:lo=m
  else:hi=m
 assert f(lo)<=u<=f(hi)
 return [str(lo),str(hi)]
rows=[]
for us in [[QQ(2)/7,QQ(3)/8,QQ(7)/9],[QQ(3)/5,QQ(4)/7,QQ(2)/9]]:
 rows.append(dict(independent_uniforms=list(map(str,us)),geometric_inverse=inverse(us),original_product_coordinates=[beta_inverse(us[0],33),beta_inverse(us[1],22),[str(us[2]),str(us[2])]],initialized_event=us[0]<=QQ(4)/9 and us[2]>QQ(4)/9))
out=dict(schema='Theory405GeometricOriginalEventBridge-v1',automatic_promotions=0,checks=rows,
 receiver='Actual positive geometric angular density fromTheory404 and original product Beta(3,3) x Beta(2,2) x Uniform density fromTheory399/402.',
 constructor='Let U=T_geo(theta) be the actual Rosenblatt map. Put t1=F_Beta33^-1(U1), t2=F_Beta22^-1(U2), t3=U3. This is an almost-everywhere invertible state-preserving map between these two declared original probability receivers. Its inverse uses the inverse geometric Rosenblatt map, now enclosed on two changed tuples.',
 actual_initialized_event='The pullback event is T_geo,1(theta)<=4/9 and T_geo,3(theta)>4/9. Its geometric probability is exactly20/81. It is generally not the raw-coordinate box theta1<=4/9,theta3>4/9. Retain the event flag, first two ternary digits and all remaining tail digits.',
 conditional_streams='After conditioning on that transformed event, the selected prefix pair is uniform on4x5 allowed labels; U2 and remaining tails of U1,U3 are independent uniforms independent of that label. A bijective address partition produces independent streams while retaining the complete inverse data.',
 guards=['This supplies an actual measurable probability/state adapter with certified finite inverses. It does not intertwine geometric generator, force, CIR physical clock or the original seven-rule program.','The source product Beta event and raw geometric-density event are distinct until this explicit map is applied.','Retaining only the flag loses the selected prefix labels and is not invertible.','Inverse quintic sampling remains analytic/interval-bisection; the original finite-machine instruction admission is separate.'],native_ports=0)
(D/'conditional-inverse-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 6 certified geometric inverse boxes and actual transformed event20/81')
