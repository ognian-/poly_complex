"""Exact bounded free-cochain homotopy over Z/p^n; needs Sage Python."""
import argparse,json,sys
from pathlib import Path
from sage.all import ZZ,matrix,vector,gcd
SCHEMA='FiniteFreeHomotopyInput-v1'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def integer(x,name,lo=None,hi=None):
 need(type(x) is int and x.bit_length()<=256,name+' must be a bounded integer, not Boolean')
 need((lo is None or x>=lo) and (hi is None or x<=hi),name+' outside bounds');return x
def mat(x,rows,cols,name,m):
 need(type(x) is list and len(x)==rows,name+' row count')
 need(all(type(r) is list and len(r)==cols for r in x),name+' column count')
 vals=[integer(a,name+' entry')%m for r in x for a in r]
 return matrix(ZZ,rows,cols,vals)
def lists(A):return [[int(x) for x in row] for row in A.rows()]
def zero(A,m):return all(int(x)%m==0 for x in A.list())
def check(payload):
 need(type(payload) is dict,'input object required')
 need(set(payload)=={'schema','prime','exponent','source_dimensions','target_dimensions','source_differentials','target_differentials','map'},'exact fields required')
 need(payload['schema']==SCHEMA,'wrong schema')
 p=integer(payload['prime'],'prime',2,65521);need(ZZ(p).is_prime(proof=True),'prime is not prime')
 n=integer(payload['exponent'],'exponent',1,12);m=p**n
 ds=payload['source_dimensions'];dt=payload['target_dimensions']
 need(type(ds) is list and type(dt) is list and 1<=len(ds)==len(dt)<=5,'degree range must match, length1..5')
 ds=[integer(x,'source dimension',0,6) for x in ds];dt=[integer(x,'target dimension',0,6) for x in dt];L=len(ds)
 need(sum(ds)>0 and sum(dt)>0,'empty total receiver')
 need(type(payload['source_differentials']) is list and len(payload['source_differentials'])==L-1,'source differential count')
 need(type(payload['target_differentials']) is list and len(payload['target_differentials'])==L-1,'target differential count')
 need(type(payload['map']) is list and len(payload['map'])==L,'map degree count')
 S=[mat(x,ds[i+1],ds[i],'source differential',m) for i,x in enumerate(payload['source_differentials'])]
 T=[mat(x,dt[i+1],dt[i],'target differential',m) for i,x in enumerate(payload['target_differentials'])]
 F=[mat(x,dt[i],ds[i],'cochain map',m) for i,x in enumerate(payload['map'])]
 for i in range(L-2):need(zero(S[i+1]*S[i],m),'source d squared is nonzero');need(zero(T[i+1]*T[i],m),'target d squared is nonzero')
 for i in range(L-1):need(zero(T[i]*F[i]-F[i+1]*S[i],m),'map does not commute with differentials')
 variables=[(i,a,b) for i in range(1,L) for a in range(dt[i-1]) for b in range(ds[i])]
 equations=[(i,a,b) for i in range(L) for a in range(dt[i]) for b in range(ds[i])]
 need(len(variables)<=64 and len(equations)<=128,'linear system budget exceeded')
 # h^i:C^i -> D^(i-1); delta(h)^i=d_D^(i-1)h^i+h^(i+1)d_C^i.
 A=matrix(ZZ,len(equations),len(variables));rhs=vector(ZZ,[F[i][a,b] for i,a,b in equations])
 for row,(i,a,b) in enumerate(equations):
  for col,(j,c,d) in enumerate(variables):
   if j==i and d==b:A[row,col]+=T[i-1][a,c]
   if j==i+1 and c==a:A[row,col]+=S[i][d,b]
 # A is an integer lift; U A V = diagonal. Unimodular operations are also
 # invertible modulo m. Each equation reduces to one scalar congruence.
 if A.ncols():D,U,V=A.smith_form();need(U*A*V==D,'Smith identity failure')
 else:D=A;U=matrix.identity(ZZ,A.nrows());V=matrix.identity(ZZ,0)
 b=U*rhs;y=vector(ZZ,A.ncols());obstruction=None
 for i in range(A.nrows()):
  diagonal=D[i,i] if i<min(D.nrows(),D.ncols()) else ZZ(0)
  g=gcd(diagonal,m)
  if b[i]%g:
   witness=U.row(i);need(all(x%g==0 for x in witness*A) and (witness*rhs)%g!=0,'invalid obstruction certificate')
   obstruction=dict(equation=i,modulus=int(g),linear_combination=[int(x) for x in witness],right_side_residue=int((witness*rhs)%g));break
  if i<A.ncols() and diagonal:
   mod=m//int(g)
   y[i]=0 if mod==1 else int((diagonal//g).inverse_mod(mod)*(b[i]//g))%mod
 out=dict(schema='FiniteFreeHomotopyResult-v1',status='checked',coefficient_ring=dict(prime=p,exponent=n,modulus=m),source_dimensions=ds,target_dimensions=dt,cochain_map_verified=True,linear_system=dict(equations=len(equations),unknowns=len(variables)),same_as_zero_in_homotopy_category=obstruction is None,derived_zero_under_bounded_free_source=obstruction is None,automatic_promotions=0,native_ports=0)
 if obstruction is not None:
  out['obstruction']=obstruction;out['obstruction_system']=dict(matrix=lists(A),right_side=[int(x) for x in rhs]);return out
 x=V*y;H=[None]+[matrix(ZZ,dt[i-1],ds[i]) for i in range(1,L)]
 for k,(i,a,b) in enumerate(variables):H[i][a,b]=int(x[k])%m
 for i in range(L):
  actual=matrix(ZZ,dt[i],ds[i])
  if i:actual+=T[i-1]*H[i]
  if i<L-1:actual+=H[i+1]*S[i]
  need(zero(actual-F[i],m),'reconstructed homotopy equation failed')
 out['homotopy']=[lists(h) for h in H[1:]];out['all_homotopy_equations_verified']=True
 return out

def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--input',required=True);args=a.parse_args()
 try:
  p=Path(args.input);need(p.stat().st_size<=1000000,'input byte budget exceeded');d=json.loads(p.read_text());out=check(d);code=0
 except (ValueError,TypeError,KeyError,OverflowError) as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,sort_keys=True,indent=2));return code
if __name__=='__main__':sys.exit(main())
