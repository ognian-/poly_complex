"""Exact rational formal graph constructor on the actual Fermat cubic.

A graph key is (four diagonal exponents with coordinate4 normalized to0,
permutation); output terms are sandwiched by the actual hyperplane pi3.
This constructs actual algebraic correspondence formulas. The module is a
research callable, not a search-native executor or a Chow equality oracle.
"""
from fractions import Fraction as Q
from itertools import product
I=tuple(range(5));ZERO=(0,0,0,0);IDENT=(ZERO,I)
G=tuple(product(range(3),repeat=4))
def normalize(g):return tuple((g[i]-g[4])%3 for i in range(4))
def permute(s,g):
 h=[0]*5
 for i in range(5):h[s[i]]=(*g,0)[i]
 return normalize(h)
def compose_key(a,b):
 g,s=a;h,t=b;u=permute(s,h)
 return tuple((g[i]+u[i])%3 for i in range(4)),tuple(s[t[i]]for i in range(5))
def add(a,b):
 c=dict(a)
 for k,v in b.items():
  c[k]=c.get(k,Q(0))+v
  if not c[k]:del c[k]
 return c
def scale(a,c):return {k:v*c for k,v in a.items()if v*c}
def multiply(a,b):
 c={}
 for k,v in a.items():
  for l,w in b.items():
   m=compose_key(k,l);c[m]=c.get(m,Q(0))+v*w
 return {k:v for k,v in c.items()if v}
def singleton(k):return {k:Q(1)}
def inverse_perm(s):return tuple(s.index(i)for i in range(5))
def sigma(i):
 s=list(I);s[0],s[i]=s[i],s[0];return tuple(s)
def rho(i):
 r=[0]*5;r[i]=1;return normalize(r)
def pair_projector(i):
 a=[1]*5;a[i]=2
 return {(g,I):Q(2 if sum(a[k]*g[k]for k in range(4))%3==0 else -1,81)for g in G}
def matrix_unit(i,j):
 if not(0<=i<5 and 0<=j<5):raise ValueError('five literal coordinate slots required')
 return multiply(multiply(singleton((ZERO,sigma(i))),pair_projector(0)),singleton((ZERO,inverse_perm(sigma(j)))))
def cm_matrix_unit(i,j):
 return multiply(multiply(singleton((ZERO,sigma(i))),multiply(pair_projector(0),singleton((rho(0),I)))),singleton((ZERO,inverse_perm(sigma(j)))))
def matrix_correspondence(a,b):
 """Return pi3-sandwiched sum a_ij Eij+b_ij Rij, rational coefficients.

Basefield K=Q(zeta3) is required for b !=0. If b=0 the result descends toQ.
The exact projector and its 1/3 denominator remain a separate operand.
"""
 if len(a)!=5 or len(b)!=5 or any(len(r)!=5 for r in a+b):raise ValueError('two5x5 literal rational coefficient matrices required')
 c={}
 for i in range(5):
  for j in range(5):c=add(c,add(scale(matrix_unit(i,j),Q(a[i][j])),scale(cm_matrix_unit(i,j),Q(b[i][j]))))
 return dict(carrier='X:sum Zi^3=0 in P4',basefield='Q'if not any(Q(v)for r in b for v in r)else'Q(zeta3)',coefficient_ring='Q',descent=('one-half K/Q corestriction of the displayed K-defined sum' if not any(Q(v) for r in b for v in r) else 'Q coefficient cycle defined over K; Q basefield descent not asserted'),sandwich='pi3=(Delta-sum h^(3-i)x h^i/3)',terms=[dict(diagonal=list(g)+[0],permutation=list(s),coefficient=str(v))for(g,s),v in sorted(c.items())],authority='literal formal algebraic cycle construction under separately proved graph relations',search_native=False)
def tensor_cycle(pairs,coefficients):
 """Actual products of disjoint-slot pullbacks of pair graph cycles.

Each pair cycle takes two5x5 rational matrices. This does not infer a missing
coefficient decomposition of an arbitrary supplied Hodge class.
"""
 if len(pairs)!=len(coefficients):raise ValueError('one actual pair correspondence per slot pair required')
 slots=[v for p in pairs for v in p]
 if sorted(slots)!=list(range(len(slots))):raise ValueError('every tensor slot exactly once required')
 return dict(carrier='X^'+str(len(slots)),codimension=3*len(pairs),factors=[dict(slots=list(p),cycle=matrix_correspondence(*c))for p,c in zip(pairs,coefficients)],operation='intersection product of smooth disjoint-slot pullbacks',search_native=False,authority='literal product cycle; target equality requires supplied rational coefficients')
