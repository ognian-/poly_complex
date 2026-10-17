"""Actual weighted-P1 observer composed into a certified continuation/inverse bracket."""
from sage.all import *
import importlib.util
from service_common_v1 import run,rational,pin
sp=importlib.util.spec_from_file_location('period429','campaign-code/theory429/analytic/period_linear_v1.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
R=RealBallField(192);C=ComplexBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','sector','start','end','level','time_cells','observation'}or z['schema']!='Theory430PeriodContinuationRequest-v1'or z['receiver']!='actual-octic-beta-P1-continuation-inverse':raise ValueError('exact selected period continuation receiver required')
 k=z['sector'];n=z['level'];M=z['time_cells'];start=rational(z['start'],QQ,QQ(1)/4,2);end=rational(z['end'],QQ,QQ(1)/2,3)
 if type(k)is not int or k not in[1,2]or type(n)is not int or not 1<=n<=3 or type(M)is not int or not 2<=M<=16 or end<=start:raise ValueError('positive ordered continuation and bounded discretization required')
 ob=z['observation']
 if type(ob)is not list or len(ob)!=2:raise ValueError('observed period rational interval required')
 lo=rational(ob[0],QQ,QQ(1)/2,1);hi=rational(ob[1],QQ,QQ(1)/2,1)
 if hi<lo or hi-lo>QQ(1)/100:raise ValueError('narrow ordered observation required')
 a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8;L=end-start;step=L/M;initial=C(-start).hypergeometric([C(a),C(b)],[C(c)]).real();q=R(0);rows=[]
 for i in range(M):
  t=start+(i+QQ(1)/2)*step
  v=old.evaluate(dict(schema='Theory429PeriodLinearRequest-v1',receiver='actual-octic-selected-beta-Euler-period',sector=k,t=str(t),level=n))
  # Read Sage ball output back as interval through its real-ball parser.
  val=R(v['retained_linear_projection']);q+=step*val;rows.append(dict(t=str(t),projected_derivative=str(val)))
 spatial=R(QQ(9)*(end**4-start**4)/(65536*16**n))
 temporal=R(L**3*a*(a+1)*(a+2)*b*(b+1)*(b+2)/(24*M*M*c*(c+1)*(c+2)))
 err=spatial+temporal;continued=initial+q+R(0,err.upper());direct=C(-end).hypergeometric([C(a),C(b)],[C(c)]).real();assert continued.overlaps(direct)
 # J is strictly decreasing; inverse on declared[0,4] has derivative lowerbound m.
 m=R(a*b/c)*R(5)**(-a-1);observed=R((lo+hi)/2,(hi-lo)/2);distance=continued-observed;radius=QQ(max(abs(distance.lower()),abs(distance.upper())))/QQ(m.lower());inv=[max(QQ(0),end-radius),min(QQ(4),end+radius)]
 if inv[0]>=inv[1]:raise ValueError('observation has no certified inverse neighborhood')
 J0=R(1);J4=C(-4).hypergeometric([C(a),C(b)],[C(c)]).real()
 if not(lo>J4.upper()and hi<1):raise ValueError('observation must lie in the exact monotone image of[0,4]')
 return dict(schema='Theory430PeriodContinuationOutput-v1',status='PASS',request=z,initial_period=str(initial),continued_period=str(continued),held_out_direct_period=str(direct),spatial_P1_error=str(spatial),time_midpoint_error=str(temporal),time_nodes=rows,unique_inverse_parameter_interval=list(map(str,inv)),inverse_derivative_floor=str(m),inverse_proof='On[0,4], -Jprime>=a*b/c*5^(-a-1)>0. Every period in the input observation has a unique inverse there; mean-value gives the displayed inverse enclosure from the independent retained-moment continuation.',temporal_proof='Composite midpoint on the exact Jprime costs L³ sup|Jthird|/(24M²); sup|Jthird|<=a(a+1)(a+2)E[u³]. Add at each midpoint its certified P1 derivative defect; the midpoint sum of convex t³ is bounded by its displayed exact integral.',guard='Selected real scalar normalized period only. No original24/Pham integral marking, full GaussManin inverse, algebraic cycle map or uniform Cantor measure identification.',source=pin('../poly-assist/sources/arxiv/2609.39171/source/hemisph_arxiv.tex'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
