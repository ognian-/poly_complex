"""Separately callable checked retained-pair cup on the actual Work2 cubical3-skeleton."""
from pathlib import Path
from fractions import Fraction as Q
import sys,json,argparse
sys.path.insert(0,'apoly');import theory345_overlap as C
sys.path.insert(0,str(Path(__file__).parent));from partition_dispatcher_v1 import encode_partition
COUNTS=[81,324,486,324]
def avg(k,a,groups):
 n=len(C.AXIS_SETS[k]);out=[Q(0)]*len(a)
 for g in groups:
  for axis in range(n):
   v=sum((a[n*i+axis]for i in g),Q(0))/len(g)
   for i in g:out[n*i+axis]=v
 return out
def parse(k,z,groups,integral):
 if type(k)is not int or not 0<=k<=3 or type(z)is not dict or set(z)!={'coarse','detail'}:raise ValueError('degree and exact pair schema')
 out=[]
 for key in ['coarse','detail']:
  a=z[key]
  if type(a)is not list or len(a)!=COUNTS[k]or any(type(x)not in [str,int]for x in a):raise ValueError('cochain shape/rational scalar')
  try:out.append([Q(x)for x in a])
  except(ValueError,ZeroDivisionError):raise ValueError('exact rational scalar')
 coarse,detail=out
 if avg(k,coarse,groups)!=coarse or any(avg(k,detail,groups)):raise ValueError('pair not in im E directsum ker E')
 total=[a+b for a,b in zip(*out)]
 if integral and any(x.denominator!=1 for x in total):raise ValueError('pair outside transported integral lattice')
 return total

def split(k,a,groups):
 e=avg(k,a,groups);return {'coarse':list(map(str,e)),'detail':[str(x-y)for x,y in zip(a,e)]}
def execute(z):
 if type(z)is not dict or set(z)!={'schema','operation','partition','coefficient_lattice','left','right'}or z['schema']!='Theory411RetainedCupRequest-v1':raise ValueError('request schema')
 g=z['partition'];encode_partition(g)
 if z['coefficient_lattice']not in ['Q','transported-Z']:raise ValueError('coefficient lattice')
 integral=z['coefficient_lattice']=='transported-Z';l=z['left']
 if type(l)is not dict or set(l)!={'degree','pair'}:raise ValueError('left schema')
 p=l['degree'];a=parse(p,l['pair'],g,integral)
 if z['operation']=='cup':
  r=z['right']
  if type(r)is not dict or set(r)!={'degree','pair'}:raise ValueError('right schema')
  q=r['degree'];b=parse(q,r['pair'],g,integral)
  if p+q>3:raise ValueError('cup outside actual3skeleton degree')
  k=p+q;v=[sum((c*a[x]*b[y]for((u,x),(w,y)),c in C.cellular_diagonal(k,j).items()if u==p and w==q),Q(0))for j in range(COUNTS[k])]
 elif z['operation']=='differential':
  if z['right']is not None or p==3:raise ValueError('differential degree/right guard')
  k=p+1;v=[sum((c*a[i]for i,c in C.boundary(k,{j:1}).items()),Q(0))for j in range(COUNTS[k])]
 else:raise ValueError('unknown operation')
 pair=split(k,v,g);assert parse(k,pair,g,integral)==v
 return {'schema':'Theory411RetainedCupResponse-v1','status':'PASS','degree':k,'pair':pair,'coefficient_lattice':z['coefficient_lattice'],'receiver':'actual original cubical3skeleton; arbitrary canonical partition of81; transported integral lattice when requested','native_composable':False,'automatic_promotions':0}
def main():
 pa=argparse.ArgumentParser();pa.add_argument('--input',required=True);a=pa.parse_args()
 try:
  def obj(items):
   out={}
   for k,v in items:
    if k in out:raise ValueError('duplicate key')
    out[k]=v
   return out
  z=json.loads(Path(a.input).read_text(),object_pairs_hook=obj,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite')));print(json.dumps(execute(z)));return 0
 except(ValueError,TypeError,KeyError,OSError)as ex:print(json.dumps({'status':'GUARD_REJECTED','reason':str(ex),'automatic_promotions':0}));return 2
if __name__=='__main__':raise SystemExit(main())
