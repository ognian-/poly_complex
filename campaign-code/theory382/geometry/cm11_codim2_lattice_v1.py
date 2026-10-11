"""Exact divisor-product Tate lattice for the pinned CM11 square."""
from sage.all import *
import argparse,json,pathlib,hashlib,sys,itertools
ROOT=pathlib.Path(__file__).resolve().parents[3]
SOURCE=ROOT/'campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json'
DIGEST='8fed7b88929743f50f548d7a6cde00facd045891db8cdad634587f3232141242'
SCHEMA='Theory382CM11CodimTwoInput-v1'
def pairs_unique(rows):
 out={}
 for k,v in rows:
  if k in out:raise ValueError('duplicate key')
  out[k]=v
 return out

def matrices():
 K=CyclotomicField(11);z=K.gen();alpha=(z-z**-1)/11
 J=matrix(ZZ,10,10,lambda i,j:(alpha*z**(i-j)).trace());B=J.inverse().change_ring(ZZ)
 def mul(a):return matrix(ZZ,10,10,lambda i,j:(a*z**j).list()[i]if i<len((a*z**j).list())else 0)
 D=[B]+[mul(1+z**k)*B*mul(1+z**k).transpose()-2*B for k in range(1,5)]
 Z=zero_matrix(ZZ,10);mats=[block_matrix([[M,Z],[Z,Z]])for M in D]+[block_matrix([[Z,Z],[Z,M]])for M in D]
 for k in range(10):
  R=mul(z**k);mats.append(block_matrix([[Z,B*R.transpose()],[R*B,Z]]))
 b4=list(itertools.combinations(range(20),4));cols=list(itertools.combinations_with_replacement(range(20),2))
 def entry(r,c):
  i,j,k,l=b4[r];A=mats[cols[c][0]];B=mats[cols[c][1]]
  return A[i,j]*B[k,l]+B[i,j]*A[k,l]-A[i,k]*B[j,l]-B[i,k]*A[j,l]+A[i,l]*B[j,k]+B[i,l]*A[j,k]
 C=matrix(ZZ,len(b4),len(cols),entry)
 return mats,C,b4,cols

def run(x):
 if set(x)!={'schema','prime','coefficient_prime','power','codimension','marking'}:raise ValueError('exact input fields required')
 if x['schema']!=SCHEMA:raise ValueError('schema mismatch')
 p=x['prime'];ell=x['coefficient_prime']
 if type(p)!=int or p not in [23,67]:raise ValueError('only pinned reduction primes23,67')
 if type(ell)!=int or ell not in [2,23]or ell==p:raise ValueError('only retained prime-to-p coefficient markings2,23')
 if type(x['power'])!=int or x['power']!=2 or type(x['codimension'])!=int or x['codimension']!=2:raise ValueError('exact square/codimension-two receiver required')
 if x['marking']!='retained-polarization-trace-generator':raise ValueError('retained local polarization marking required')
 raw=SOURCE.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=DIGEST:raise ValueError('pinned Frobenius source changed')
 old=next(r for r in json.loads(raw)['rows']if r['prime']==p);F=matrix(ZZ,old['Frobenius_H1_power_basis_matrix']);FF=block_diagonal_matrix(F,F)
 mats,C,b4,cols=matrices();assert all(FF*M*FF.transpose()==p*M for M in mats)
 blocks=[]
 for k in range(5):
  ri=[i for i,b in enumerate(b4)if sum(v<10 for v in b)==k];ci=[j for j in range(C.ncols())if any(C[i,j]for i in ri)]
  T=C.matrix_from_rows_and_columns(ri,ci).smith_form(transformation=False);sf=[int(abs(T[i,i]))for i in range(min(T.dimensions()))if T[i,i]]
  assert all(d==1 for d in sf);blocks.append(dict(left_degree=k,rows=len(ri),columns=len(ci),rank=len(sf),smith=sf))
 rank=sum(b['rank']for b in blocks);assert rank==165
 return dict(schema='Theory382CM11CodimTwoOutput-v1',status='checked',prime=p,coefficient_prime=ell,power=2,codimension=2,ambient_rank=4845,divisor_count=20,product_count=210,rank=rank,blocks=blocks,divisor_Frobenius_checked=True,products_Frobenius_weight='p^2 by multiplicativity',rational_Tate_dimension=165,rational_dimension_authority='completed Theory380 actual all-power Frobenius weight theorem, not finite-field fixed-space rank',integral_divisor_products_equal_Tate_lattice=True,divided_squares_needed=False,marking=x['marking'],physical_marking_supplied=False,all_power_integral_generation_proved=False,whole_parent_closed=False,native_ports=0,automatic_promotions=0)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);a=a.parse_args()
 try:
  raw=pathlib.Path(a.input).read_bytes()
  if len(raw)>100000:raise ValueError('input exceeds100000 bytes')
  x=json.loads(raw,object_pairs_hook=pairs_unique);out=run(x);code=0
 except (ValueError,TypeError,KeyError,StopIteration)as e:out=dict(schema='Theory382CM11CodimTwoOutput-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));sys.exit(code)
