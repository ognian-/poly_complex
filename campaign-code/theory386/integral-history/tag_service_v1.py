from pathlib import Path
from fractions import Fraction as Q
import json,runpy,sys,argparse,signal
D=Path(__file__).resolve().parent;T=runpy.run_path(str(D/'changed_tag_v1.py'))
def execute(z):
 if type(z)is not dict or set(z)!={'schema','state'}or z['schema']!='ChangedTagInput-v1':raise ValueError('ExactChangedTagInput-v1')
 s=z['state']
 if type(s)is not int or not 4<=s<=255:raise ValueError('Literalencodedinteger4..255')
 vals,audit=T['evaluate'](Q(s));out=int(T['ordinary'](vals[T['final']]));N=s.bit_length()-1;a=s%2;b=(s//2)%2;tail=(s-2**N)//4;production=29 if a==0 else 7;direct=s//4+(2**(N-2))*(production-1);assert out==direct
 newN=out.bit_length()-1;plen=newN-N+2
 if plen not in(2,4):raise ArithmeticError('Productionlength')
 aa=0 if plen==4 else 1;tt=out%(2**(N-2));recovered=2**N+4*tt+2*b+aa;assert recovered==s
 return dict(schema='ChangedTagResult-v1',status='checked',input=s,output=out,retained_old_length=N,retained_deleted_second_bit=b,recovered=recovered,all176_DAG_nodes_checked=len(audit),primitive_signature=['pow','principal_log'],audit=audit,source376_identification=False,automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args();signal.signal(signal.SIGALRM,lambda*a:(_ for _ in()).throw(TimeoutError('180seconds')));signal.alarm(180)
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('5000bytebound')
  print(json.dumps(execute(json.loads(f.read_text()))));sys.exit(0)
 except TimeoutError as e:print(json.dumps(dict(status='bounded-resource-stop',reason=str(e))));sys.exit(3)
 except(ValueError,KeyError,TypeError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));sys.exit(2)
