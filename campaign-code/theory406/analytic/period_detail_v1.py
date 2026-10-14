"""Second-derivative detail bounds on genuine geometric period integrands."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import time,json,os
D=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory406/analytic');ROOT=D.parents[2];os.chdir(ROOT)
src=Path('campaign-code/theory404/analytic/geometric_connection_v1.py').read_text()
head=src[:src.index('rows=[]')];mid=src[src.index('def integrand('):src.index('def enclosure(')]
ns={'__file__':str(D/'period_detail_v1.py')};exec(head+'\n'+mid,ns)
R,integrand,periods,enc=[ns[k]for k in ['R','integrand','periods','enc']]
def second(box,z,kind):
    u=R(*box);S=3*(u-R(1)/2)**2+R(1)/4;sp=6*u-3;spp=6
    Q=(1-u)**3+(1-R(z))*u**3;qp=-3+6*u-3*R(z)*u**2;qpp=6-6*R(z)*u
    if Q.lower()<=0:raise ValueError('branch enclosure crosses zero')
    aa=QQ(2)/3;bb=QQ(kind)/3
    lp=-aa*sp/S-bb*qp/Q
    lpp=-aa*(spp/S-(sp/S)**2)-bb*(qpp/Q-(qp/Q)**2)
    n,np,npp=(1-u,R(-1),R(0))if kind==1 else(u*(1-u),1-2*u,R(-2))
    return 3*S**(-aa)*Q**(-bb)*(npp+2*np*lp+n*(lpp+lp**2))
rows=[]
for z in [QQ(2)/7,QQ(4)/5]:
    for kind in [1,2]:
        for N in [32,64]:
            start=time.perf_counter();old=R(0);new=R(0)
            for i in range(N):
                a,b=QQ(i)/N,QQ(i+1)/N;h=b-a;m=(a+b)/2
                old+=h*integrand((a,b),z,kind)
                value=h*integrand((m,m),z,kind);err=h**3*abs(second((a,b),z,kind)).upper()/24
                new+=value+R(-err,err)
            sec=time.perf_counter()-start
            target=periods(z)[0,0]if kind==1 else periods(1-z)[0,1]/R(z)**(QQ(1)/3)
            assert new.overlaps(target) and old.overlaps(target)
            rows.append({'z':str(z),'kind':kind,'cells':N,'range_width':str(old.absolute_diameter()),
                         'midpoint_with_certified_detail_width':str(new.absolute_diameter()),
                         'new_enclosure':enc(new),'narrower':new.absolute_diameter()<old.absolute_diameter(),
                         'costs':{'range_integrand_calls':N,'midpoint_integrand_calls':N,'second_derivative_interval_calls':N,
                                  'combined_wall_seconds':sec,'precision_bits':180}})
out={'schema':'Theory406GeometricPeriodDerivativeDetail-v1','automatic_promotions':0,'checks':rows,
     'proof':'On each interval width h, midpoint integration differs by at most h^3 sup|f second|/24. The second derivative is evaluated from the explicit logarithmic derivatives of S^-2/3 Q^-b, retaining numerator zeros separately. Bounds sum by the triangle inequality.',
     'receiver':'Actual regularized adjacent C_a period integrands with original deck-closing and phase conventions retained, at new z2/7,4/5.',
     'cost_boundary':'Derivative evaluations are counted separately from primitive integrand calls. No equal-operation or equal-wall-time claim is made.',
     'marked_original_boundary':'The literal rank-four original Pham receiver has alpha=-1/3 on the root path and a pinned exact connection in theory404/root/marking. The scalar midpoint error mechanism applies componentwise only after branchwise derivative bounds on its actual transported integrand are supplied. These rank-two checks do not compute its marking, C matrix or kernel.',
     'guards':['The broad octic/marked-period adapter remains pending.','A smaller error interval does not identify an exact rational cycle.','A cell with Q crossing zero is rejected and must be split.'], 'native_ports':0}
(D/'period-detail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS eight new certified derivative-detail controls;',sum(x['narrower']for x in rows),'narrower; derivative costs explicit')
