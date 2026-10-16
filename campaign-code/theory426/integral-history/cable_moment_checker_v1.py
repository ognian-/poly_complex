"""Checked changed edge bubbles for the literal degree-one Hplus receiver."""
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent
ns={'__file__':str(D/'cable_actual_potential_v1.py')};src=(D/'cable_actual_potential_v1.py').read_text();exec(src[:src.index('cache={}')],ns)
QQ,P,x,RB,integ,ratint,val,ells=[ns[k]for k in ['QQ','P','x','RB','integ','ratint','val','ells']]
def execute(r):
 if type(r)is not dict or set(r)!={'schema','receiver','edge','power','potential_scale'}or r['schema']!='Theory426CableMomentRequest-v1'or r['receiver']!='original-degree1-Hplus':raise ValueError('exactschemaandreceiver')
 e,p=r['edge'],r['power']
 if type(e)is not int or not 0<=e<324 or type(p)is not int or not 2<=p<=6 or type(r['potential_scale'])is not int or r['potential_scale']!=1:raise ValueError('literal edge, power2..6, actualpotential1')
 ell=ells[e];d=ell**-2;b=x**p*(1-x)**p;N=integ(b*b);alpha=integ(b.derivative()**2)/N;beta=integ(b.derivative(2)**2)/N;I2=ratint(b*b,2,ell)/N;I4=ratint(b*b,4,ell)/N;J2=ratint(b.derivative(2)*b,2,ell)/N
 vec=ns['vector'];a=vec(QQ,[alpha*d+QQ(1)/4,0])-I2/4;m2=vec(QQ,[beta*d*d+alpha*d/2+QQ(1)/16,0])+d*J2/2-I2/8+I4/16;A=val(a,ell);M=val(m2,ell);V=M-A*A
 if not V>0 or not A>RB(alpha*d):raise ValueError('momentpostcheck')
 return dict(status='PASS',edge=e,power=p,length=str(ell),mean_rational_log=list(map(str,a)),second_rational_log=list(map(str,m2)),mean_ball=str(A),memory_defect_ball=str(V),old_potential_omission_detected=True,coefficient_domain='Q + Q log(1+ell), evaluated outward with224bitArb',automatic_promotions=0)
try:
 if len(sys.argv)!=2:raise ValueError('oneJSONfile')
 b=Path(sys.argv[1]).read_bytes()
 if len(b)>2048:raise ValueError('2048bytecap')
 def pairs(xs):
  o={}
  for k,v in xs:
   if k in o:raise ValueError('duplicatekey')
   o[k]=v
  return o
 r=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(r)
except (ValueError,TypeError,KeyError,OSError)as ex:out={'status':'REFUSED','reason':str(ex),'automatic_promotions':0}
print(json.dumps(out))
