from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13;assert c**28==-1
M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
R=PolynomialRing(K,names=('X','Y','Z'));X,Y,Z=R.gens();F=X**28+Y**28+Z**28;rows=[]
for n,M in enumerate([M12,M23,M12*M23,M23*M12,M12*M23*M12]):
 assert M.apply_map(lambda x:x**27).transpose()*M==1
 xx,yy,zz=M*vector([X,Y,Z]);assert xx**28+yy**28+zz**28==F
 # q:E:r²+s⁴+1=0, r=X14/Z14,s=Y7/Z7; pulled holomorphic form has canonical polynomialX13Y6Z6.
 poly=M.det()*xx**13*yy**6*zz**6
 coeffs=[poly.monomial_coefficient(X**(4*j+3)*Y**13*Z**(9-4*j))for j in range(3)]
 rows.append({'matrix_index':n,'matrix':[[str(x)for x in r]for r in M.rows()],'projected_holomorphic_coefficients':list(map(str,coeffs)),'nonzero_H1_correspondence':any(coeffs)})
assert any(r['nonzero_H1_correspondence']for r in rows)
out={'schema':'Theory400ExplicitHermitianTateOperand-v1','field':'F729','field_modulus':str(K.modulus()),'source_curve':'H:X28+Y28+Z28=0, smoothHermitian genus351','C7_map':'x=−(X/Z)^4,y=(Y/Z)^14; y²=x7−1','C7_map_degree':56,'elliptic_map':'r=(X/Z)^14,s=(Y/Z)^7; E:r²+s4+1=0, chooseorigin(s=0,r=i),i²=−1','elliptic_map_degree':98,'new_correspondences':'(p,q composed M)_*[H] inCH1(C7×E); Jacobian homomorphisms andtheirRosati transposes','residue_projection':'q*ds/r is −X13Y6Z6 timescanonicalresidue differential; pullbyM multipliesdetM; p-subspace selected bydiagonalμ4×μ14 average, prime-to3 order56. Displayed coefficients differonlybyfixednonzeropullbacknormalizations.','results':rows,'existence_nonzero_H1':True,'original_prescribed_isogeny_CRT_at2_5':False,'remaining':'Compute composition degrees andintegralHom matrix, enforcekernelδ7andcoprime10 CRT conditions, then compareoriginaldegreeonepair. A nonzerohomalone neednotbe the prescribedisogeny.','automatic_promotions':0}
(P/'hermitian-explicit-correspondence-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS explicit changedHermitian maps',[(r['matrix_index'],r['nonzero_H1_correspondence'])for r in rows])
