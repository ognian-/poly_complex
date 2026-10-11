"""Bounded exact minimal syzygy covers over a finite rational exterior algebra.
Left coefficients multiply basis images on the left, including every Koszul sign.
This is a finite linear/Nakayama adapter, not a claim of running Schreyer's GB.
"""
from pathlib import Path
import json,sys,argparse,re
import sympy as S
class GuardError(ValueError):pass
def integer(x,lo,hi):
 if type(x)is not int or not lo<=x<=hi:raise GuardError('literal integer out of range')
 return x
def rational(x):
 if type(x)is int and abs(x).bit_length()<=64:return S.Rational(x)
 if type(x)is str and len(x)<=80 and re.fullmatch(r'-?\d+(?:/[1-9]\d*)?',x):
  y=S.Rational(x)
  if abs(int(y.p)).bit_length()<=64 and int(y.q).bit_length()<=64:return y
 raise GuardError('exact bounded rational required; no floats or Boolean')
def sign(a,b):
 if a&b:return 0
 return -1 if sum((a>>i)&1 for i in range(8) for j in range(i) if (b>>j)&1)%2 else 1
def left(v,a,n):
 N=1<<n;out=S.zeros(v.rows,1)
 for j,x in enumerate(v):
  b=j%N;s=sign(a,b)
  if s:out[j//N*N+(a|b)]+=s*x
 return out
def expand(cols,n,rows):
 return S.Matrix.hstack(*[left(v,a,n)for v in cols for a in range(1<<n)]) if cols else S.zeros(rows,0)
def encode(M):return [[str(x)for x in row]for row in M.tolist()]
def run(data):
 if type(data)is not dict or set(data)!={'schema','variables','target_rank','columns','steps'} or data['schema']!='FiniteRationalExteriorResolutionInput-v1':raise GuardError('schema or unknown field')
 n=integer(data['variables'],1,3);rank=integer(data['target_rank'],1,4);steps=integer(data['steps'],1,3);N=1<<n;c=data['columns']
 if type(c)is not list or not 1<=len(c)<=6:raise GuardError('1..6 supplied free generators')
 cols=[]
 for v in c:
  if type(v)is not list or len(v)!=rank*N:raise GuardError('dense ordered coefficient vector required')
  cols.append(S.Matrix([rational(x)for x in v]))
 out=[];ranks=[rank,len(cols)]
 for k in range(steps):
  F=expand(cols,n,rank*N)
  if F.cols>192:raise GuardError('declared finite matrix budget exceeded')
  basis=F.nullspace();K=S.Matrix.hstack(*basis)if basis else S.zeros(F.cols,0)
  radical=[left(v,1<<i,n)for v in basis for i in range(n)]
  J=S.Matrix.hstack(*radical)if radical else S.zeros(F.cols,0)
  jb=J.columnspace();span=S.Matrix.hstack(*jb)if jb else S.zeros(F.cols,0);chosen=[];current=span.rank()
  for v in basis:
   bigger=span.row_join(v);r=bigger.rank()
   if r>current:chosen.append(v);span=bigger;current=r
  G=expand(chosen,n,F.cols)
  assert F*G==S.zeros(F.rows,G.cols)
  assert G.rank()==len(basis)
  assert len(chosen)==len(basis)-J.rank()
  out.append(dict(step=k+1,target_free_rank=rank,source_free_rank=len(cols),linear_kernel_dimension=len(basis),radical_dimension=J.rank(),minimal_kernel_generator_count=len(chosen),kernel_generators=[list(map(str,v))for v in chosen],expanded_differential=encode(F),expanded_next_differential=encode(G),composition_zero=True,image_equals_kernel=True))
  rank=len(cols);cols=chosen;ranks.append(len(cols))
  if not cols:break
 return dict(schema='FiniteRationalExteriorResolutionResult-v1',status='checked',variables=n,field='Q',basis_order='mask; component then mask; x0<x1<x2',free_ranks=ranks,steps=out,finite_exact_through=len(out),minimal_new_covers=True,input_presentation_minimal_not_assumed=True,integral_saturation_claimed=False,automatic_promotions=0,native_composition=False)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>100000:raise GuardError('100000 byte input limit')
  out=run(json.loads(raw));print(json.dumps(out,sort_keys=True))
 except (GuardError,json.JSONDecodeError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
if __name__=='__main__':main()
