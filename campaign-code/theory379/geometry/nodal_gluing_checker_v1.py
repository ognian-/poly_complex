#!/usr/bin/env python3
"""Exact torus gluing quotient for supplied labelled nodal dual graphs.
Geometric realization, stability and the abelian extension class are separate.
"""
import argparse,json,sys,math
from fractions import Fraction

def integer(x,lo=0,hi=32):
 if type(x)!=int or not lo<=x<=hi: raise ValueError('bounded integer required')
 return x

def rat(x):
 if type(x) not in (int,str):raise ValueError('exact rational required')
 q=Fraction(x)
 if len(str(q))>150:raise ValueError('rational budget')
 return q

def solve(d):
 if set(d)!={'schema','vertex_genera','edges','gluing','spanning_tree','require_product'} or d['schema']!='NodalGluingInput-v1':raise ValueError('schema/fields')
 g=d['vertex_genera']; n=len(g)
 if not 1<=n<=16:raise ValueError('vertex budget')
 for x in g:integer(x)
 E=d['edges'];m=len(E)
 if m>32 or len(d['gluing'])!=m:raise ValueError('edge budget/dimension')
 for e in E:
  if type(e)!=list or len(e)!=2:raise ValueError('edge pair')
  for a in e:integer(a,0,n-1)
 q=list(map(rat,d['gluing']))
 if any(x==0 for x in q):raise ValueError('locally free gluing must be nonzero')
 T=d['spanning_tree']
 if len(T)!=n-1 or len(set(T))!=len(T):raise ValueError('tree cardinality')
 parent=list(range(n))
 def root(a):
  while parent[a]!=a:a=parent[a]
  return a
 for j in T:
  integer(j,0,m-1);a,b=E[j];a,b=root(a),root(b)
  if a==b:raise ValueError('tree cycle')
  parent[a]=b
 if len({root(i) for i in range(n)})!=1:raise ValueError('disconnected')
 # Gauge q_e -> c_target*q_e/c_source, root c_0=1.
 c=[None]*n;c[0]=Fraction(1);adj=[[] for _ in g]
 for j in T:
  a,b=E[j];adj[a].append((b,1/q[j]));adj[b].append((a,q[j]))
 todo=[0]
 while todo:
  a=todo.pop()
  for b,f in adj[a]:
   if c[b] is None:c[b]=c[a]*f;todo.append(b)
 normalized=[c[b]*q[j]/c[a] for j,(a,b) in enumerate(E)]
 if any(normalized[j]!=1 for j in T):raise AssertionError('tree normalization')
 beta=m-n+1
 if type(d['require_product'])!=bool:raise ValueError('Boolean product request')
 if d['require_product'] and beta:raise ValueError('nonseparating torus forbids product-of-normalization Jacobians')
 return {'status':'checked','vertex_genera':g,'arithmetic_genus':sum(g)+beta,'torus_rank':beta,'tree_gauge':[str(x) for x in c],'normalized_gluing':[str(x) for x in normalized],'cycle_coordinates':{str(j):str(normalized[j]) for j in range(m) if j not in T},'incidence_smith_nonzero':[1]*(n-1),'normalization_product_guard':beta==0,'nontrivial_abelian_extension_not_computed':True,'geometric_realization_supplied':False,'semantic_native_port':False,'automatic_promotions':0}

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=open(a.input,'rb').read(1000001)
  if len(raw)>1000000:raise ValueError('input budget')
  result=solve(json.loads(raw))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError) as e:result={'status':'guard-rejected','reason':str(e),'automatic_promotions':0}
 print(json.dumps(result,sort_keys=True));return 0 if result['status']=='checked' else 2
if __name__=='__main__':sys.exit(main())
