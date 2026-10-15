from sage.all import *
from pathlib import Path
import json,gzip,sys,hashlib
D=Path(__file__).parent
MATH=D/'signed-contraction-matrices-v1.json.gz';OLD=Path('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz')
def unpack(z):return matrix(ZZ,*z['shape'],{(i,j):a for i,j,a in z['entries']})
def fill(q):
 if type(q)is not dict or set(q)!={'schema','internal_strand','homological_degree','cycle'}:raise ValueError('exact request schema')
 if q['schema']!='Theory419SignedCycleRequest-v1' or type(q['internal_strand'])is not int or q['internal_strand']!=21:raise ValueError('only actual strand21')
 n=q['homological_degree']
 if type(n)is not int or n not in[4,5]:raise ValueError('homological degree4or5')
 raw=json.loads(gzip.decompress(OLD.read_bytes()));hs=json.loads(gzip.decompress(MATH.read_bytes()));dn=unpack(raw['maps'][str(n)]);up=unpack(raw['maps'][str(n+1)]);h=unpack(hs['h'+str(n)])
 if type(q['cycle'])is not list or len(q['cycle'])!=dn.ncols() or any(type(v)is not int or abs(v)>10**9 for v in q['cycle']):raise ValueError('exact integral coordinates within finite bound')
 c=vector(ZZ,q['cycle'])
 if dn*c!=0:raise ValueError('input is not a cycle in original signed complex')
 b=h*c
 if up*b!=c:raise ValueError('actual homotopy identity failed')
 return dict(schema='Theory419SignedCycleFill-v1',status='PASS',internal_strand=21,homological_degree=n,primitive=list(map(int,b)),exact_boundary_equals_cycle=True,native_composable=False,automatic_promotions=0,guards='Original integral PBW repair basis and signs; fixed internalstrand21 only; no geometric oruniformresolutionclaim.',dependencies=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())for p in[MATH,OLD]])
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one JSON request path required')
  q=json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=lambda pairs:dict(pairs)if len(dict(pairs))==len(pairs)else(_ for _ in()).throw(ValueError('duplicate keys')))
  print(json.dumps(fill(q),indent=2))
 except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
