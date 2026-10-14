from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
P=Path(__file__).parent;D=json.load(open('theory329-scroll-receiver.json'));p=101
R=PolynomialRing(GF(p),names=tuple('u'+str(i)for i in range(9)));U=R.gens();T=PolynomialRing(R,names=('a','b','c'));z=T.gens();S=PolynomialRing(GF(p),names=tuple('x'+str(i)for i in range(6)));F=S(D['integral_cubic']);out=[]
for piv in combinations(range(6),3):
 free=[i for i in range(6)if i not in piv];xs=[None]*6
 for i,v in zip(piv,z):xs[i]=v
 for row,i in enumerate(free):xs[i]=sum(U[3*row+j]*z[j]for j in range(3))
 pol=F(*xs);I=R.ideal(pol.coefficients());gb=I.groebner_basis();empty=(list(gb)==[R(1)])
 out.append({'pivot_rows':list(piv),'equations':[str(q)for q in I.gens()],'groebner_basis':[str(q)for q in gb],'empty_over_algebraic_closure':empty});print(piv,'empty',empty,'basislen',len(gb),flush=True)
 (P/'cubic-plane-scheme-output-v1.json').write_text(json.dumps({'schema':'Theory402CubicPlaneScheme-v1','prime':p,'charts_complete':len(out),'rows':out,'automatic_promotions':0},indent=2)+'\n')
print('ALL20',all(r['empty_over_algebraic_closure']for r in out),flush=True)
