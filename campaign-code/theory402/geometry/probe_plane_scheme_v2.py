from sage.all import *
from pathlib import Path
from itertools import combinations
import json
P=Path(__file__).parent;D=json.load(open('theory329-scroll-receiver.json'));p=101
R=PolynomialRing(GF(p),names=tuple('u'+str(i)for i in range(9)));U=R.gens();T=PolynomialRing(R,names=('a','b','c'));z=T.gens();S=PolynomialRing(GF(p),names=tuple('x'+str(i)for i in range(6)));F=S(D['integral_cubic']);old=json.load(open(P/'cubic-plane-scheme-output-v1.json'));out=[]
for piv in combinations(range(6),3):
 prior=next((r for r in old['rows']if r['pivot_rows']==list(piv)and r['empty_over_algebraic_closure']),None)
 if prior:
  out.append(dict(prior,chart_kind='full graph chart; inherited necessary completed computation'));continue
 free=[i for i in range(6)if i not in piv];xs=[None]*6;n=0;active=[]
 for i,v in zip(piv,z):xs[i]=v
 for row,i in enumerate(free):
  terms=[]
  for j in range(3):
   if i>piv[j]:terms.append(U[n]*z[j]);active.append([i,j]);n+=1
  xs[i]=sum(terms,T(0))
 pol=F(*xs);I=R.ideal(pol.coefficients());gb=I.groebner_basis();empty=(list(gb)==[R(1)])
 out.append({'pivot_rows':list(piv),'chart_kind':'disjoint row-echelon cell; first independent rows are pivots','active_positions':active,'number_variables':n,'equations':[str(q)for q in I.gens()],'groebner_basis':[str(q)for q in gb],'empty_over_algebraic_closure':empty});print(piv,'n',n,'empty',empty,flush=True)
 (P/'cubic-plane-scheme-output-v2.json').write_text(json.dumps({'schema':'Theory402CubicPlaneScheme-v2','prime':p,'cells_complete':len(out),'rows':out,'all_algebraic_planes_excluded':len(out)==20 and all(r['empty_over_algebraic_closure']for r in out),'automatic_promotions':0},indent=2)+'\n')
assert len(out)==20 and all(r['empty_over_algebraic_closure']for r in out);print('ALL20 EMPTY OVER F101bar; proper Grassmann specialization excludes all Qbar planes',flush=True)
