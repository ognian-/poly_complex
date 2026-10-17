from sage.all import *
from pathlib import Path
from itertools import product
import json,time
D=Path(__file__).parent;start=time.time()
R=PolynomialRing(QQ,'a');F=NumberField(R.gen()**4+2,'a');a=F.gen();R=PolynomialRing(F,'z');E=F.extension(R.gen()**2-a*a*R.gen()-1,'z');z=E.gen();a=E(a)
R=PolynomialRing(E,'r');L=E.extension(R.gen()**2-z,'r');r=L.gen();z=L(z);a=L(a);assert r**8==-1 and z**8==1
raw=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));polys=[{tuple(e):L(E(c))for e,c in row['full_primitive_polynomial']}for row in raw['cycle_equations']];mons=sorted(set(e for p in polys for e in p));M=matrix(L,[[p.get(e,0)for p in polys]for e in mons]);B=matrix(QQ,[[QQ(c)for c in row]for row in json.load(open('campaign-code/theory428/geometry/octic-higher-jets-output-v1.json'))['bivariate_kernel']]);A=M*B.T
zero=[i for i,e in enumerate(mons)if e[0]+e[1]==6 and e[3]+e[4]==6 and e[2]+e[5]==6];other=[i for i in range(len(mons))if i not in zero]
# Select rational combinations in the constant space having no four CM characters.
def coords(c):
 out=[]
 for cc in (list(L(c))+[E(0)]*2)[:2]:
  for dd in (list(E(cc))+[F(0)]*2)[:2]:out.extend((list(F(dd))+[QQ(0)]*4)[:4])
 return out
C=matrix(QQ,[coords(A[i,j])[h]for i in [] for j in []])if False else matrix(QQ,[[coords(A[i,j])[h]for j in range(A.ncols())]for i in other for h in range(16)])
ker=C.right_kernel_matrix();Z=A*ker.T
inds=Z.pivot_rows() if False else Z.transpose().pivot_rows();ind=Z.pivots();print('constantzero rank',Z.rank(),'cols',len(ind),flush=True);assert Z.rank()==6
coefs=B.T*ker.T
triples=list(product(range(8),repeat=3));rows=[]
for idx in ind:
 p={e:Z[i,idx]for i,e in enumerate(mons)if Z[i,idx]};assert len(p)<=6
 weights=[]
 for aa,bb,cc in triples:
  w=-sum(c/r**((e[1]+1)+(e[4]+1)+(e[5]+1))*z**(-aa*(e[1]+1)-bb*(e[4]+1)-cc*(e[5]+1))for e,c in p.items())/ZZ(512)**2
  assert w in QQ,('nonrational',idx,aa,bb,cc,w)
  weights.append(QQ(w))
 # All343 primitive pair monomials, not only the selected six.
 for j,k,l in product(range(7),repeat=3):
  e=(6-j,j,6-l,6-k,k,l)
  val=-512*r**(j+k+l+3)*sum(w*z**(aa*(j+1)+bb*(k+1)+cc*(l+1))for (aa,bb,cc),w in zip(triples,weights))
  assert val==p.get(e,0),(idx,e,val,p.get(e,0))
 assert sum(weights)==0
 rows.append(dict(original64_weights=list(map(str,coefs.column(idx))),plane_weights=[dict(index=i,root_exponents=list(triples[i]),coefficient=str(w))for i,w in enumerate(weights)if w],primitive_polynomial=[[list(e),str(c)]for e,c in p.items()],coefficient_denominator=int(lcm(w.denominator()for w in weights)),support_size=sum(bool(w)for w in weights)))
 print('basis',len(rows),'support',rows[-1]['support_size'],'denom',rows[-1]['coefficient_denominator'],time.time()-start,flush=True)
# General parameter containment and smooth-root criterion.
P=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5','rr','qq','ee','s','t'));x0,x1,x2,x3,x4,x5,rr,qq,ee,s,t=P.gens();f=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8+s*x0**4*x1**4+t*x3**4*x4**4
assert f(x0=rr*x1,x3=qq*x4,x2=ee*x5)==x1**8*(rr**8+s*rr**4+1)+x4**8*(qq**8+t*qq**4+1)-x5**8*(ee**8+1)
out=dict(schema='Theory429OcticMovingPlaneInverse-v1',status='PASS',field='E(r), r²=z, z²−a²z−1=0, a4+2=0; inherited embedding',plane_family=dict(ideals=['x0-r_a(s)*x1','x3-q_b(t)*x4','x2-eta_c*x5'],root_equations=['r_a^8+s*r_a^4+1=0','q_b^8+t*q_b^4+1=0','eta_c^8+1=0'],central_roots='r_a=r*z^a,q_b=r*z^b,eta_c=r*z^c',cover_degree=512,dimension=2,degree=1,multiplicity=1),basis=rows,rank=6,full_class_comparison_monomials=343,full_rational_coefficients=True,ambient_coefficient_sum_zero=True,determinant_normalization='−512 product(r^(j+1) q^(k+1) eta^(l+1)); paired variable order(0,1,3,4,2,5) has even parity and third F pair negative',guards=['Smooth local family around0 with s,t≠±2, characteristiczero; root labels continued on finite etale cover.','This realizes six constant classes with rational cycle coefficients over an algebraic splitting field; no descent of individual ideals toQ asserted.','Original24/Pham integral marking, four remaining constant CM classes, Chow equality and generalHodge remain open.'],automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'octic-moving-planes-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),time.time()-start)
