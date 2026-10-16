"""Read-only exact filler for the fixed original signed22 integral cycle receiver."""
from pathlib import Path
import json,gzip,sys,hashlib
D=Path(__file__).parent
PIN='1a2802446dbc93bb13a400abab97c85c5bd701276a831d8916010b1c776a651f'
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def mul(M,x):
 if len(x)!=M['shape'][1]:raise ValueError('matrix domain mismatch')
 y=[0]*M['shape'][0]
 for i,j,a in M['entries']:y[i]+=a*x[j]
 return y

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','cycle'}or z['schema']!='Theory425Signed22CycleRequest-v1'or z['receiver']!='original-signed22-PBW-Moore-d3-kernel':raise ValueError('exact original receiver required')
 c=z['cycle']
 if type(c)is not list or len(c)!=1206 or any(type(v)is not int or abs(v)>=10**64 for v in c):raise ValueError('1206 bounded integer coefficients required')
 pp=D/'signed22-filler-factors-v1.json.gz'
 if hashlib.sha256(pp.read_bytes()).hexdigest()!=PIN:raise ValueError('factor pin changed')
 fac=load(pp);oldpath=Path('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz')
 if hashlib.sha256(oldpath.read_bytes()).hexdigest()!='a6d7e7a0de4e1baef4724651458225ca6a995f570c38b97bdcdf8de212193066':raise ValueError('original differential pin changed')
 old=load(oldpath)
 if any(mul(old['d3'],c)):raise ValueError('not an original integral d3-cycle')
 co=mul(fac['coordinate_inverse_numerator'],[c[i]for i in fac['coordinate_rows']]);num=mul(fac['projected_preimage_columns'],co);den=fac['coordinate_inverse_denominator']
 if any(a%den for a in num):raise ValueError('integral filler certificate failure')
 f=[a//den for a in num]
 if mul(old['d4'],f)!=c:raise ValueError('boundary identity failure')
 return dict(schema='Theory425Signed22CycleFiller-v1',status='PASS',filler=f,original_boundary_identity=True,integral=True,automatic_promotions=0,root_adjudicated=False,native_composable=False)
if __name__=='__main__':
 try:
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>200000:raise ValueError('bounded JSON request required')
  def pairs(items):
   d={}
   for k,v in items:
    if k in d:raise ValueError('duplicate JSON key')
    d[k]=v
   return d
  z=json.loads(raw,object_pairs_hook=pairs);print(json.dumps(evaluate(z)))
 except(ValueError,TypeError,KeyError)as ex:print(json.dumps(dict(status='REJECT',reason=str(ex),automatic_promotions=0)));sys.exit(2)
