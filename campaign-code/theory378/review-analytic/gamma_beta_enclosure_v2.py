"""Positive rational Euler Gamma/Beta enclosures with shared normalization.
Review v2: retain exact positive lower endpoint if absolute dyadic rounding vanishes.
Declared finite exp/log approximation; no algebraic period or cycle claim.
"""
from fractions import Fraction as F
from pathlib import Path
import json,argparse,runpy,time,math
M=runpy.run_path(str(Path(__file__).resolve().parents[1] / 'analytic' / 'analytic_receivers_v1.py'))
def run(d):
 t=time.perf_counter()
 if not isinstance(d,dict) or d.get('schema')!='Theory378GammaBetaInput-v1' or set(d)-{'schema','a','b','n','bits','tolerance'}:raise ValueError('schema/fields')
 a=M['rat'](d['a']);b=M['rat'](d['b']);n=M['integer'](d['n'],1,4096);bits=M['integer'](d['bits'],32,128);tol=M['rat'](d['tolerance'])
 if not 0<a<=4 or not 0<b<=4 or not 0<tol<1:raise ValueError('positive parameters/tolerance')
 x=a+b;ratio=F(math.factorial(n))
 for j in range(n+1):ratio*=(x+j)/((a+j)*(b+j))
 delta=lambda z:(z+z*z/2)/n
 down=lambda z:F((z*2**bits).__floor__(),2**bits)
 up=lambda z:F((z*2**bits).__ceil__(),2**bits)
 raw_lower=M['expminus'](delta(x),bits)[0]*ratio
 lower=down(raw_lower)
 # Keep the certified positive rational when the chosen absolute grid is too coarse.
 lower_rounding_fallback=(lower==0)
 if lower_rounding_fallback:lower=raw_lower
 upper=up(ratio/M['expminus'](delta(a)+delta(b),bits)[0])
 rel=(upper-lower)/lower
 ln=M['log_interval'](F(n),max(32,bits//2))
 gammas=[]
 for z in [a,b,x]:
  factor=F(math.factorial(n))
  for j in range(n+1):factor/=z+j
  vlow=factor/M['expminus'](z*ln[0],bits)[1];vhi=factor/M['expminus'](z*ln[1]+delta(z),bits)[0]
  gammas.append({'x':z,'lower':down(vlow),'upper':up(vhi)})
 return {'schema':'Theory378GammaBetaOutput-v1','status':'tolerance-met' if rel<=tol else 'budget-stop-valid-enclosures','a':a,'b':b,'n':n,'bits':bits,'Beta_interval':[lower,upper],'positive_lower_exact_fallback':lower_rounding_fallback,'Beta_interval_decimal':[float(lower),float(upper)],'relative_width':rel,'relative_width_decimal':float(rel),'shared_normalization':'n^(a+b) cancels exactly against n^a*n^b before interval evaluation','Gamma_intervals':gammas,'rational_product_steps':4*(n+1),'elapsed_seconds':time.perf_counter()-t,'coefficient_domain':'positive real rational parameters','native_ports':0,'automatic_promotions':0,'algebraic_relation_or_cycle_claimed':False}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:o=run(json.loads(Path(a.input).read_text()))
 except (ValueError,KeyError,ZeroDivisionError) as e:
  print(json.dumps({'schema':'Theory378GammaBetaOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(o,default=M['enc'],indent=2))
