from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();K=GF(3**6,'a');g=K.multiplicative_generator();zz=g**104;L=GF(3**504,'b');emb=K.hom([K.modulus().change_ring(L).roots()[0][0]],L);R=PolynomialRing(K,'x');x=R.gen();S=PolynomialRing(K,'z');z=S.gen();T=PolynomialRing(L,'X');X=T.gen();ii=emb(g**182);c=emb(g**13);M12=matrix(L,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(L,[[1,0,0],[0,c,c],[0,-c**27,c**27]]);M=M12*M23
E=EllipticCurve(L,[-1,0]);O=E(0)
def q(P):
 a,b,c=P
 if not c:
  ep=(a/b)**14/ii;assert ep*ep==1;return E(2*ep,0)
 V=(b/c)**7;W=(a/c)**14/ii
 assert W*W==V**4+1
 if not V:return O if W==1 else E(0,0)
 return E(2*(W+1)/V**2,4*(W+1)/V**3)
inf=(X**28+1).roots(multiplicities=False);assert len(inf)==28
infval=2*sum((q(M*vector(L,[a,1,0]))for a in inf),O)
rows=[];vals=[]
for k in range(7):
 a=zz**k;rs=[(a-zz**j).sqrt()for j in range(7)if j!=k];norm=prod(z+r for r in rs)
 ev=sum(norm[2*j]*(a-x)**j for j in range(4));od=sum(norm[2*j+1]*(a-x)**j for j in range(3));u=-ev;v=(x-a)*od
 assert x**7-1-v*v==(x-a)*u*u
 ur=T([emb(a)for a in u]).roots(multiplicities=False);assert len(ur)==3
 val=-3*infval
 for xx in ur:
  yy=sum(emb(a)*xx**j for j,a in enumerate(v.list()));xr=(X**4+xx).roots();yr=(X**14-yy).roots();assert sum(e for _,e in xr)==4 and sum(e for _,e in yr)==14
  val+=sum((ea*eb*q(M*vector(L,[aa,bb,1]))for aa,ea in xr for bb,eb in yr),O)
 assert 2*val==O
 vals.append(val);rows.append({'branch_exponent':k,'u':str(u),'v':str(v),'image':list(map(str,val))})
 print(k,val,flush=True)
assert sum(vals,O)==O
# E[2] basis (0,0),(1,0), third point(2,0).
lookup={tuple(O):[0,0],tuple(E(0,0)):[1,0],tuple(E(1,0)):[0,1],tuple(E(2,0)):[1,1]}
F2=GF(2);tests=[]
from itertools import combinations
for shifts in combinations(range(7),3):
 mat=matrix(F2,6,6,lambda i,j:lookup[tuple(vals[(j+shifts[i//2])%7])][i%2])
 tests.append({'shifts':list(shifts),'rank2':int(mat.rank()),'matrix':[[int(a)for a in row]for row in mat]})
out={'schema':'Theory406HermitianHalfFullTwoTorsion-v1','field_base':'GF729 fixed original a model','evaluation_splitting_field_degree':504,'rows':rows,'E2_basis':['(0,0)','(1,0)'],'selected_triples':tests,'delta7_image':rows[0]['image'],'two_plane_delta_rule':'(m M/2+n N)(delta7)=0 iff m even; such maps have even norm','three_factor_claim':'Any rank6 triple gives actual isogeny J7→E³ with odd degree by complete etale2torsion injectivity. Exact degree and field-of-definition beyond F729 remain separate.','automatic_promotions':0,'seconds':time.time()-start}
(D/'Hermitian-all2-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('ranks',sorted(set(t['rank2']for t in tests)),flush=True)
