"""Strict fixed-strand integral fillers and primitive-free cochain correction."""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip,sys,hashlib
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(D))
from unit_elimination_v1 import solve,matvec,transpose
PINS={
 'campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz':'ba2a487a947e94d029b20455a96fc4ef2bc13130d78d92b1beacfba3fe1385c3',
 'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz':'a6d7e7a0de4e1baef4724651458225ca6a995f570c38b97bdcdf8de212193066',
 'campaign-code/theory426/integral-history/d2-unit-factors-v1.json.gz':'15d59966a9be21b93b753acc8bcde92aa4508dfcb32f8d1db5eafc5d459a8a19',
 'campaign-code/theory426/integral-history/d3-unit-factors-v1.json.gz':'0b8edea35f8f90f28f1bb261c7d45e8d31fce3948065dbd0cef327c048509ec8',
 'campaign-code/theory426/integral-history/d3T-unit-factors-v1.json.gz':'96d699efac02822da42b955ae260d35ca84efa281e477a6eb701d38351715b76'}
def read(p):
 b=(R/p).read_bytes()
 if hashlib.sha256(b).hexdigest()!=PINS[p]:raise ValueError('dependency hash drift')
 return json.loads(gzip.decompress(b))
def no_duplicates(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def rational(x):
 if type(x)is not list or len(x)!=2 or any(type(t)is not int for t in x) or abs(x[0])>1000000 or not 1<=x[1]<=1000000:raise ValueError('canonical bounded rational pair')
 q=Q(*x)
 if [q.numerator,q.denominator]!=x:raise ValueError('noncanonical rational')
 return q
def execute(req):
 if type(req)is not dict or set(req)!={'schema','receiver','mode','coefficients'} or req['schema']!='Theory426Signed22SourceRequest-v1' or req['receiver']!='original-signed22-PBW-Moore-strand':raise ValueError('exact schema and receiver')
 lower=read('campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');high=read('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz');cs=req['coefficients'];mode=req['mode']
 if type(cs)is not list:raise ValueError('coefficient list')
 if mode in ('fill-H1','fill-H2'):
  k=1 if mode=='fill-H1' else 2;a=lower['d2'] if k==1 else high['d3'];boundary=lower['d1']if k==1 else lower['d2']
  if len(cs)!=a['shape'][0] or any(type(v)is not int or abs(v)>1000000 for v in cs):raise ValueError('bounded integer vector')
  if any(matvec(boundary,cs)):raise ValueError('not a cycle in actual original differential')
  f=read(f'campaign-code/theory426/integral-history/d{k+1}-unit-factors-v1.json.gz');x=solve(f,cs)
  if any(v.denominator!=1 for v in x) or matvec(a,x)!=list(map(Q,cs)):raise ValueError('failed original boundary postcheck')
  return dict(status='PASS',mode=mode,filler=[int(v)for v in x],boundary_verified=True,receiver=req['receiver'],automatic_promotions=0)
 if mode!='correct-cochain3' or len(cs)!=1206:raise ValueError('mode/length')
 f=list(map(rational,cs));d3t=transpose(high['d3']);d4t=transpose(high['d4']);df=matvec(d4t,f)
 if any(x.denominator!=1 for x in df):raise ValueError('actual coboundary is not integral')
 fac=read('campaign-code/theory426/integral-history/d3T-unit-factors-v1.json.gz');h=solve(fac,[-v for v in f],mod_one=True);ft=[a+b for a,b in zip(f,matvec(d3t,h))]
 if any(x.denominator!=1 for x in ft) or matvec(d4t,ft)!=df:raise ValueError('cochain correction postcheck')
 norms=[0]*high['d3']['shape'][1]
 for i,j,v in high['d3']['entries']:norms[j]+=abs(v)
 bd=Q(max(norms),2);err=max(abs(a-b)for a,b in zip(ft,f))
 if err>bd or max(map(abs,h))>Q(1,2):raise ValueError('norm bound postcheck')
 return dict(status='PASS',mode=mode,integral_cochain=[int(v)for v in ft],primitive=[[v.numerator,v.denominator]for v in h],coboundary_verified=True,error=str(err),bound=str(bd),lifting_cocycle='0: H3=0 on this fixed strand',supplied_primitive_required=False,receiver=req['receiver'],automatic_promotions=0)
def main():
 try:
  if len(sys.argv)!=2:raise ValueError('one JSON input file')
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>150000:raise ValueError('150000 byte cap')
  req=json.loads(b,object_pairs_hook=no_duplicates,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')));out=execute(req)
 except (ValueError,KeyError,TypeError,IndexError,OSError) as e:out={'status':'REFUSED','reason':str(e),'automatic_promotions':0}
 print(json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
