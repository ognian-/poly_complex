from sage.all import *
import json,pathlib,itertools,sys,time
P=pathlib.Path(__file__).resolve().parent
p=int(sys.argv[1]);piv=tuple(map(int,sys.argv[2].split(',')));r=PolynomialRing(GF(p),names=['a'+str(i)for i in range(9)],order='degrevlex');a=r.gens();T=PolynomialRing(r,names=['u','v','w']);uv=T.gens();non=[k for k in range(6)if k not in piv];coord=[]
for k in range(6):
 coord.append(uv[piv.index(k)]if k in piv else sum(a[3*i+non.index(k)]*uv[i]for i in range(3)))
X=PolynomialRing(GF(p),names=['x'+str(i)for i in range(6)]);F=X(json.load(open('theory329-scroll-receiver.json'))['integral_cubic']);ft=F(*coord);eq=list(ft.coefficients());start=time.monotonic();G=r.ideal(eq).groebner_basis(algorithm='libsingular:slimgb');unit=(len(G)==1 and G[0]==1)
out=dict(prime=p,pivots=piv,variables=9,coefficient_equations=len(eq),unit_ideal=unit,basis=list(map(str,G)),elapsed_seconds=time.monotonic()-start)
(P/('cubic329-GF'+str(p)+'-chart'+''.join(map(str,piv))+'-v1.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='basis'}))
