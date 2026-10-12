"""Finite marked two-term automorphisms invisible on kernel and cokernel."""
from pathlib import Path
import json,sys
MAX_BYTES=4096

def check(q):
 if type(q)is not dict or set(q)!={'p','n','k','a','receiver'}:raise ValueError('exact keys p,n,k,a,receiver required')
 if any(type(q[x])is not int for x in ('p','n','k','a')):raise ValueError('integer fields required; bool and float rejected')
 p,n,k,a=(q[x]for x in('p','n','k','a'))
 if p not in(3,5,7) or not 2<=n<=12 or not 1<=k<n or not 0<=a<p:raise ValueError('bounds p in3,5,7;2<=n<=12;1<=k<n;0<=a<p')
 if q['receiver']!='marked-two-term-parallel-automorphism':raise ValueError('literal marked two-term receiver required')
 I=[[int(i==j)for j in range(n)]for i in range(n)];D=[[int(i==j+k)for j in range(n)]for i in range(n)];F=[r[:]for r in I];F[n-1][0]=a
 def mm(A,B):return[[sum(A[i][r]*B[r][j]for r in range(n))%p for j in range(n)]for i in range(n)]
 assert mm(D,F)==D and all(F[i][j]==I[i][j]for i in range(n)for j in range(n-k,n))
 assert mm(F,[[I[i][j] if (i,j)!=(n-1,0) else(-a)%p for j in range(n)]for i in range(n)])==I
 return dict(ring=f'F{p}[e]/e^{n}',basis=[f'e^{i}'for i in range(n)],degrees=[-1,0],differential=D,term_minus1_map=F,term0_map=I,kernel_basis_exponents=list(range(n-k,n)),cokernel_basis_exponents=list(range(k)),induced_kernel_map='identity',induced_cokernel_map='identity',actual_chain_isomorphism=True,homotopic_to_identity=(a==0),exact_marked_term_identity=(a==0),ghost_square_zero=True,homotopy_obstruction='Any R-linear h gives equal endpointchanges e^k h=h e^k; proposed endpointchanges are(a e^(n-1),0).',parallel_family_distinct_homotopy_classes=p,original_native_diagram_constructed=False,authority='exact finite chain calculation with stated ring-linear homotopy lemma',automatic_promotions=0)
def hook(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def main():
 try:
  if len(sys.argv)!=2:raise ValueError('one input JSON path required')
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>MAX_BYTES:raise ValueError('input byte budget4096 exceeded')
  q=json.loads(b,object_pairs_hook=hook);print(json.dumps(dict(status='accepted',result=check(q))))
 except (ValueError,AssertionError,OSError,UnicodeError)as e:print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));return2=2;return return2
 return 0
if __name__=='__main__':sys.exit(main())
