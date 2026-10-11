#!/usr/bin/env python3
"""Exact moment-correspondence and stabilizer checker for (P1)^n."""
import argparse,json,sys,itertools,math
from fractions import Fraction

def rat(x):
 if type(x) not in (int,str):raise ValueError('exact rational required')
 q=Fraction(x)
 if len(str(q))>150:raise ValueError('rational budget')
 return q

def solve(d):
 keys={'schema','weights','areas','level','cotangent_sign','moment_sign','require_free_regular'}
 if set(d)!=keys or d['schema']!='ToricMomentInput-v1':raise ValueError('schema/fields')
 w=d['weights'];n=len(w)
 if not 1<=n<=6 or len(d['areas'])!=n:raise ValueError('dimension budget')
 if any(type(k)!=int or not 0<abs(k)<=30 for k in w):raise ValueError('nonzero integer weights')
 a=list(map(rat,d['areas']));ell=rat(d['level'])
 if any(t<=0 for t in a):raise ValueError('positive area scales')
 if type(d['cotangent_sign'])!=int or d['cotangent_sign']!=1 or type(d['moment_sign'])!=int or d['moment_sign']!=-1:raise ValueError('source conventions: dq wedge dp, mu=-sum(w*A*t)')
 if type(d['require_free_regular'])!=bool:raise ValueError('Boolean request')
 # Each active set specifies |t_i|<1; poles t_i=+/-1.
 strata=[]
 for st in itertools.product((-1,0,1),repeat=n):
  active=[i for i,t in enumerate(st) if t==0]
  center=-sum(w[i]*a[i]*st[i] for i in range(n));rad=sum(abs(w[i])*a[i] for i in active)
  hit=(abs(ell-center)<rad) if active else ell==center
  if hit:strata.append({'pole_or_interior':list(st),'stabilizer_order':math.gcd(*(abs(w[i]) for i in active)) if active else 'S1','regular':bool(active)})
 if not strata:raise ValueError('empty moment level')
 regular=all(s['regular'] for s in strata);free=all(s['stabilizer_order']==1 for s in strata)
 if d['require_free_regular'] and not(regular and free):raise ValueError('level is not free regular')
 critical=sorted({-sum(w[i]*a[i]*st[i] for i in range(n)) for st in itertools.product((-1,1),repeat=n)})
 # Coefficient of dq wedge dt_i is -w_i*A_i + w_i*A_i.
 N=4*n+2;M=2*n+1
 J=[[Fraction(0) for _ in range(M)]for _ in range(N)];J[0][0]=1
 for i in range(n):
  J[1][1+n+i]=-w[i]*a[i]
  J[2+i][1+i]=1;J[2+n+i][1+n+i]=1
  J[2+2*n+i][1+i]=1;J[2+2*n+i][0]=w[i];J[2+3*n+i][1+n+i]=1
 Omega=[[Fraction(0)for _ in range(N)]for _ in range(N)]
 def pair(u,v,c):Omega[u][v]=c;Omega[v][u]=-c
 pair(0,1,1)
 for i in range(n):pair(2+i,2+n+i,-a[i]);pair(2+2*n+i,2+3*n+i,a[i])
 pulled=[[sum(J[u][i]*Omega[u][v]*J[v][j]for u in range(N)for v in range(N))for j in range(M)]for i in range(M)]
 assert all(v==0 for row in pulled for v in row)
 residual=[pulled[0][1+n+i]for i in range(n)]
 # Exact density of sum of uniforms on [-b_i,b_i], normalized probability.
 b=[abs(w[i])*a[i] for i in range(n)];z=ell+sum(b);num=Fraction(0)
 for eps in itertools.product((0,1),repeat=n):
  h=z-sum(2*b[i]*eps[i] for i in range(n));sign=(-1)**sum(eps)
  if h>0:num+=sign*h**(n-1)
 density=num/(math.factorial(n-1)*math.prod(2*x for x in b))
 return {'status':'checked','complex_dimension':n,'moment_lagrangian_real_dimension':2*n+1,'ambient_real_dimension':4*n+2,'pullback_twoform_coefficients':[str(x) for x in residual],'spin_c1_coefficients':[2]*n,'nontrivial_action':True,'critical_values':[str(x) for x in critical],'level_strata':strata,'free_regular':free and regular,'embedded_shift_diagonal':free and regular,'normalized_moment_density_at_regular_level':str(density) if regular else None,'source_tautological_unobstructedness':'source-import with compact connected spin carrier','transformed_bounding_cochain_zero_claimed':False,'Floer_counts_computed':False,'native_response_adapter':False,'automatic_promotions':0}

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=open(a.input,'rb').read(1000001)
  if len(raw)>1000000:raise ValueError('input budget')
  result=solve(json.loads(raw))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError) as e:result={'status':'guard-rejected','reason':str(e),'automatic_promotions':0}
 print(json.dumps(result,sort_keys=True));return 0 if result['status']=='checked' else 2
if __name__=='__main__':sys.exit(main())
