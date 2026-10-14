from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();K=GF(3**6,'a');g=K.multiplicative_generator();zeta=g**104;R=PolynomialRing(K,'x');x=R.gen();S=PolynomialRing(K,'z');z=S.gen()
rs=[(1-zeta**i).sqrt() for i in range(1,7)];norm=prod(z+r for r in rs);ev=sum(norm[2*j]*(1-x)**j for j in range(4));od=sum(norm[2*j+1]*(1-x)**j for j in range(3));u=-ev;v=(x-1)*od
assert u.is_monic();assert x**7-1-v*v==(x-1)*u*u
print('u',u,'factors',u.factor(),flush=True)
rows=[]
for h,m in u.factor():
 print('factor degree',h.degree(),flush=True)
 for n in [18,36,126,252]:
  if n%(6*h.degree()):continue
  L=GF(3**n,'b');emb=K.hom([K.modulus().change_ring(L).roots()[0][0]],L);T=PolynomialRing(L,'X');X=T.gen();hh=T([emb(c)for c in h]);rt=hh.roots(multiplicities=False)
  if len(rt)!=h.degree():continue
  ok=True;support=[]
  for xx in rt:
   yy=sum(emb(c)*xx**j for j,c in enumerate(v.list()));xr=(X**4+xx).roots(multiplicities=False);yr=(X**14-yy).roots(multiplicities=False)
   if len(xr)!=4 or len(yr)!=14:ok=False;break
   support.append((xx,yy,xr,yr))
  if ok:break
 else:raise RuntimeError('extension bound exhausted')
 print('liftfield',n,flush=True)
 ii=emb(g**182);c=emb(g**13);M12=matrix(L,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(L,[[1,0,0],[0,c,c],[0,-c**27,c**27]]);M=M12*M23
 E=EllipticCurve(L,[-1,0]);O=E(0)
 def q(P):
  a,b,c=P
  if not c:
   ep=(a/b)**14/ii;assert ep*ep==1;return E(2*ep,0)
  V=(b/c)**7;W=(a/c)**14/ii
  assert W*W==V**4+1
  if not V:return O if W==1 else E(0,0)
  return E(2*(W+1)/V**2,4*(W+1)/V**3)
 val=O
 for xx,yy,xr,yr in support:
  for a in xr:
   for b in yr:val+=q(M*vector(L,[a,b,1]))
 inf=(X**28+1).roots(multiplicities=False);assert len(inf)==28
 val-=2*len(support)*sum((q(M*vector(L,[a,1,0]))for a in inf),O)
 # Separate components may not2torsion; combine later through common extension if needed.
 rows.append({'factor':str(h),'degree':h.degree(),'extension':n,'image':list(map(str,val)),'two_image':list(map(str,2*val))})
 print('image',val,'twice',2*val,flush=True)
out={'schema':'Theory406HermitianDelta-v1','half_delta_Mumford':{'u':str(u),'v':str(v),'proof':'x7−1−v²=(x−1)u², hence2[D−3infty]=delta7'},'rows':rows,'automatic_promotions':0,'seconds':time.time()-start}
(D/'Hermitian-delta-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
