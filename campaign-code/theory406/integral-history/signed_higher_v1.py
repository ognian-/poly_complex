from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory405/integral-history/signed_uniform_lifting_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('d=16;')],ns);basis,units,left=ns['basis'],ns['units'],ns['left'];d=8
A,K,_=basis(d);Ap,Kp,rp=basis(d-1);App,Kpp,rpp=basis(d-2);Appp,Kppp,rppp=basis(d-3)
# Coordinates in the explicit primitive bases are selected by their retained pivot rows.
def L(K,deg,u,rows):return matrix(ZZ,[[left(v,deg,u)[i]for i in rows]for v in K.columns()]).T
X=[L(Kp,d-1,u,basis(d)[2])for u in units];d1=block_matrix([X]);pairs=[(0,1),(0,2),(1,2)];d2=matrix.zero(ZZ,3*Kp.ncols(),3*Kpp.ncols())
for k,(i,j) in enumerate(pairs):
 d2[i*Kp.ncols():(i+1)*Kp.ncols(),k*Kpp.ncols():(k+1)*Kpp.ncols()]=L(Kpp,d-2,units[j],rp)
 d2[j*Kp.ncols():(j+1)*Kp.ncols(),k*Kpp.ncols():(k+1)*Kpp.ncols()]=L(Kpp,d-2,units[i],rp)
d3=block_matrix([[L(Kppp,d-3,units[2],rpp)],[L(Kppp,d-3,units[1],rpp)],[L(Kppp,d-3,units[0],rpp)]])
assert d1*d2==0 and d2*d3==0
assert d2.column_module()==d1.right_kernel() and d3.column_module()==d2.right_kernel() and d3.rank()==d3.ncols()
enc=lambda M:{'shape':list(M.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in M.dict().items()]}
out={'schema':'Theory406SignedHigherKoszulExactness-v1','internal_degree':d,'d1':enc(d1),'d2':enc(d2),'d3':enc(d3),'ranks':list(map(lambda M:M.rank(),[d1,d2,d3])),'integral_images_equal_primitive_kernels':True,'uniform_theorem':'For every internal degree d>=7 the signed Koszul complex 0->K_(d-3)->K_(d-2)^3->K_(d-1)^3->K_d->0 is exact overZ; the pair and triple maps use plus signs for unequal anticommuting variables.','derivation':'Let F=R(-2)^5, I=image(F->R), Q=R/I. Unit-square pivots give Q_d=0 for d>=4. Relative Koszul complexes of R and F are exact away from their degree0 generator. Two long exact sequences give H_i(K)_d=H_(i+2)(Q)_d for i>=1, while H0(K)_d=H2(Q)_d for d>=3. Every term in the Q Koszul strand vanishes for d>=7 since Q_(d-j)=0 for j<=3. Thus all homology vanishes. The degree8 exact integer lattice test is a changed receiver check of this argument, not its sole proof.','hostile':'Replacing a pair plus by a minus gives a nonzero2xy coefficient overZ. For d<=6 the Q strands need not vanish; old degree4torsion persists and minimality is not claimed.','remaining':'Uniform relative Koszul exactness is not a minimal global free resolution ofK, nor a geometric singular cup/cell adapter.','automatic_promotions':0}
(D/'signed-higher-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0));print('PASS d8 exact integral higher maps',out['ranks'])
