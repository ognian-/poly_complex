from sage.all import QQ,RealIntervalField,matrix,vector,factorial
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;R=RealIntervalField(160);p=Path('campaign-code/theory403/root-cantor/integer_filter_v1.py');sp=importlib.util.spec_from_file_location('filter403',p);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);A,q,h=mod.transition();h=QQ(h.numerator)/h.denominator;nu=1/h;P=matrix(QQ,A)/q;L=(matrix.identity(QQ,81)-P)/h
assert nu==QQ(122)/5
adj=[[(j,A[i][j])for j in range(81)if A[i][j]]for i in range(81)]
rows=[]
for start,t,N in [(0,QQ(1)/20,24),(1,QQ(1)/10,32),(40,QQ(1)/25,24)]:
 count=[int(i==start)for i in range(81)];theta=nu*t;out=[R(0)for _ in range(81)];fac=QQ(1)
 for n in range(N+1):
  if n:count=[sum(a*count[j]for j,a in r)for r in adj];fac*=theta/n/q
  assert sum(count)==q**n
  weight=(-R(theta)).exp()*R(fac)
  out=[v+weight*c for v,c in zip(out,count)]
 tail=R(theta)**(N+1)/factorial(N+1)/(1-R(theta)/(N+2)) # droppingexp(-theta) conservative
 rows.append(dict(start=start,t=str(t),steps=N,Poisson_rate=str(nu),clock='originalL81',entry_tail_bound=str(tail.upper()),return_interval=[str(out[start].lower()),str((out[start]+tail).upper())],integer_power_mass=q**N,retained_count_law='Conditional onN=n, exact A^n delta/q^n; N isindependentPoisson(nu t).'))
out=dict(schema='Theory404OriginalWork2PhysicalUniformization-v1',automatic_promotions=0,original_step=str(h),Poisson_rate=str(nu),denominator=q,exact_generator_identity='nu(P-I)=-L81, nu=122/5; using610 instead wouldspeed clockby25.',checks=rows,full_domain='Finite81stateclassicalgenerator hasfull81dimensionaldomain, uniformstationaryprobability. This isnot ad(L81 tensorI2).',guards=['A fixedstep n isnot a fixedphysicaltime t; discardingN mixes different sourcehistories.','Uniformization supplies the actualL81 semigroup and a retainedPoissoncount. It doesnot identify originalCIRforce orgeometricboundaryinitialization.'],native_ports=0)
(D/'original-uniformization-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originalL81clock and three integer-Poisson propagations')
