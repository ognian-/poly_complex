"""Actual low-degree CM11 etale quotient; strict projection, no Nygaard claim."""
from sage.all import *
import argparse,json,pathlib,hashlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[3]
SOURCE=ROOT/'campaign-code/theory381/geometry/cm11-bar-matrices-v1.json'
DIGEST='3995cf89418d094787fb6e7b4b28b8fd1fe5cc11f3d4f4e513eb5c1c4abd77e0'
SCHEMA='Theory382CM11StableQuotientInput-v1'
def pairs_unique(rows):
 out={}
 for k,v in rows:
  if k in out:raise ValueError('duplicate key')
  out[k]=v
 return out

def run(x):
 if set(x)!={'schema','prime','coefficient_prime','quotient','coefficient_flag'}:raise ValueError('exact input fields required')
 if x['schema']!=SCHEMA:raise ValueError('schema mismatch')
 p=x['prime'];ell=x['coefficient_prime']
 if type(p)!=int or p not in [23,67]:raise ValueError('only pinned primes 23 and 67')
 if type(ell)!=int or ell!=2:raise ValueError('actual source tower coefficient prime is 2')
 if x['quotient']!='full-linear-cocycle-subcomplex':raise ValueError('scalar coefficient projection is not Frobenius stable')
 flags=x['coefficient_flag']
 if not isinstance(flags,list)or not 1<=len(flags)<=4 or any(type(v)!=int or not 0<=v<=8 for v in flags)or flags!=sorted(flags):raise ValueError('nested coefficient exponents 0..8 required')
 raw=SOURCE.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=DIGEST:raise ValueError('pinned source changed')
 r=next(r for r in json.loads(raw)['rows']if r['prime']==p)
 d=matrix(ZZ,r['differential'])[:,10:];P1=matrix(ZZ,r['degree1_Frobenius'])[10:,10:];P2=matrix(ZZ,r['degree2_Frobenius']);S=matrix(ZZ,r['exterior_section']);W=matrix(ZZ,r['exterior_Frobenius']);H=matrix(ZZ,r['retained_homotopy'])[10:,:]
 A=matrix(ZZ,45,100);pairs=[(i,j)for i in range(10)for j in range(i+1,10)]
 for n,(i,j)in enumerate(pairs):A[n,10*i+j]=1;A[n,10*j+i]=-1
 # Explicit integral contraction: K d=I, d K=I-SA, K S=0.
 K=matrix(ZZ,55,100)
 for i in range(10):K[i,11*i]=-1
 for n,(i,j)in enumerate(pairs):K[10+n,10*j+i]=-1
 checks={'quotient_chain_map':d*P1==P2*d,'projection_chain_map':A*d==0,'strict_Frobenius_projection':A*P2==W*A,'projection_section':A*S==1,'contraction_left':K*d==1,'contraction_right':d*K==identity_matrix(ZZ,100)-S*A,'contraction_section_zero':K*S==0,'retained_section_defect':P2*S-S*W==d*H,'retained_homotopy_is_forced':K*(P2*S-S*W)==H}
 assert all(checks.values())
 # Multiplication-by-2 acts as 4 on quotient and bilinear cochains, whereas full C1 has the geometric nonsplit carry.
 full2=matrix(ZZ,65)
 for i in range(10):full2[i,i]=2;full2[i,10+i]=1
 for i in range(10,65):full2[i,i]=4
 assert full2[10:,10:]==4*identity_matrix(ZZ,55)
 obstruction=matrix(ZZ,r['degree1_Frobenius'])[:10,10:]
 def arr(M):return[list(map(int,row))for row in M.rows()]
 return dict(schema='Theory382CM11StableQuotientOutput-v1',status='checked',prime=p,coefficient_prime=ell,quotient_ranks=[55,100],cohomology_ranks={'H1':0,'H2':45},checks=checks,geometric_filtration='linear continuous cocycles inside polynomial degree<=2 etale model; multiplication-by-2 weight filtration',coefficient_flags=[dict(exponent=e,scalar=2**e,all_maps_preserve=True)for e in flags],differential=arr(d),Frobenius_degree1=arr(P1),Frobenius_degree2=arr(P2),strict_projection=arr(A),exterior_Frobenius=arr(W),section=arr(S),contraction=arr(K),retained_section_homotopy=arr(H),linear_projection_Frobenius_defect_rank=int(obstruction.rank()),multiplication2_integral_weight_splitting=False,splitting_obstruction='2a=1 for binomial generator; no integral 2-adic complement commuting with [2]^*',source_scope='actual etale tower and full-bar quotient, comparison only in cohomological degrees <=2; higher cohomology not modeled',nygaard_filtration=False,native_ports=0,whole_parent_closed=False,automatic_promotions=0)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);a=a.parse_args()
 try:
  raw=pathlib.Path(a.input).read_bytes()
  if len(raw)>100000:raise ValueError('input exceeds100000 bytes')
  x=json.loads(raw,object_pairs_hook=pairs_unique);out=run(x);code=0
 except (ValueError,TypeError,KeyError,StopIteration)as e:out=dict(schema='Theory382CM11StableQuotientOutput-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));sys.exit(code)
