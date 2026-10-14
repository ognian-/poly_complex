"""Separately callable certified CIR two-clock transform; no atlas mutation."""
from pathlib import Path
from fractions import Fraction
import json,sys
D=Path(__file__).parent
def run(x):
 if not isinstance(x,dict) or set(x)!={'receiver','a','z','B','lambda','q'}:raise ValueError('exact schema requires receiver,a,z,B,lambda,q')
 if x['receiver']!='actual-cir-b0-A3over2-lower-exit-v1':raise ValueError('wrong receiver')
 vals={}
 for k in ['a','z','B','lambda','q']:
  if not isinstance(x[k],str) or len(x[k])>50:raise ValueError('rational strings required')
  v=Fraction(x[k])
  if abs(v.numerator)>10**9 or v.denominator>10**9:raise ValueError('bounded rational encoding required')
  vals[k]=v
 if not Fraction(1,1000)<=vals['a']<vals['z']<vals['B']<=10:raise ValueError('require 1/1000<=a<z<B<=10')
 if not 0<=vals['lambda']<=10 or not 0<=vals['q']<=10:raise ValueError('nonnegative Laplace parameters at most10')
 source=(D/'cir_joint_v1.py').read_text();ns={'__file__':str(D/'cir_joint_service_v1.py')};exec(compile(source[:source.index('rows=[]')],str(D/'cir_joint_v1.py'),'exec'),ns)
 QQ=ns['QQ'];v=ns['joint'](*[QQ(str(vals[k]))for k in ['a','z','B','lambda','q']])
 return dict(status='PASS',receiver=x['receiver'],conditional_joint_transform_interval=ns['enc'](v),authority='certified finite special-function evaluation under the stated written BVP theorem',automatic_promotions=0,native_composable=False,guards=['Same-path two-clock transform; no independence inference.','No original geometric-force, initialized-event or seven-rule identity inferred.'])
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('usage: cir_joint_service_v1.py INPUT.json')
  print(json.dumps(run(json.loads(Path(sys.argv[1]).read_text())),indent=2))
 except (ValueError,TypeError,ZeroDivisionError,KeyError) as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0),indent=2));sys.exit(2)
