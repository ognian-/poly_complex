from pathlib import Path
from fractions import Fraction as Q
import json,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory411/integral-history'));import partition_dispatcher_v1 as P

def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','left','claim'}or q['schema']!='Theory428MovingProfileRequest-v1'or q['receiver']!='original81-label-moving-profile'or q['claim']!='retained-maximal-coupling':raise ValueError('exact schema receiver claim')
 left=q['left']
 if type(left)is not list or not 1<=len(left)<81 or any(type(i)is not int or not 0<=i<81 for i in left)or left!=sorted(set(left)):raise ValueError('proper nonempty sortedsubset')
 fp=D/'moving-profile-output-v1.json';pins=json.load(open(D/'service-pins-v1.json'));assert hashlib.sha256(fp.read_bytes()).hexdigest()==pins[fp.name]['sha256'],'changed actualprofile witness'
 right=[i for i in range(81)if i not in left];m={i:sum(P.TRANSITION[i][j]for j in left)for i in right};z=sum(m.values())
 if not z:raise ValueError('zero conditioning event')
 mu={i:Q(m[i],z)for i in right};nu={i:Q(1,len(right))for i in right};diag={i:min(mu[i],nu[i])for i in right};tv=1-sum(diag.values());C={(i,i):diag[i]for i in right if diag[i]}
 if tv:
  for i in right:
   for j in right:
    x=(mu[i]-diag[i])*(nu[j]-diag[j])/tv
    if x:C[i,j]=C.get((i,j),0)+x
 assert all(sum(v for(a,b),v in C.items()if a==i)==mu[i]and sum(v for(a,b),v in C.items()if b==i)==nu[i]for i in right)
 assert sum(v for(i,j),v in C.items()if i!=j)==tv
 return dict(status='PASS',total_variation=str(tv),coupling=[[i,j,str(v)]for(i,j),v in sorted(C.items())],all81_profile_map_injective=True,profile_pushforward_TV=str(tv),marginal_laws_preserved=True,same_law=not bool(tv),physical_clock_identified=False,automatic_promotions=0)
if __name__=='__main__':
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate')
    d[k]=v
   return d
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>4096:raise ValueError('size')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));o=execute(q)
 except(ValueError,KeyError,TypeError,OSError,AssertionError)as e:o=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(o))
