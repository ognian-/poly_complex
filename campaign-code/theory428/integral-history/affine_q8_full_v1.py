"""Full original U homology, cube deck modules and retained affine tethers."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(R/'campaign-code/theory426/integral-history/q8_metric_transport_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory426/integral-history/q8_metric_transport_v1.py')};exec(s[:s.index('if len(sys.argv)==2:')],ns)
P,E,rho=ns['P'],ns['E0'],ns['rho'];qs=[P*A*E for A in rho];vs=list(product(range(3),repeat=4));T=vector(QQ,[QQ(1)/6]*4);out=[];tables=[]
for Q in qs:
 C=Q.inverse().T;B=matrix(ZZ,80,4,lambda a,i:-floor(sum(C[j,i]*vs[a+1][j]for j in range(4))/3+QQ(1)/6));perm=[vs.index(tuple(int(v%3)for v in Q*vector(ZZ,x)))for x in vs];Z=matrix(ZZ,80,80,lambda i,j:int(perm[j+1]==i+1));F=block_matrix([[C,zero_matrix(ZZ,4,80)],[B,Z]]);out.append(F)
 assert Q.det()==F.det()==1 and perm[0]==0
 shifts=[list(map(int,[(z-int(z%3))/3 for z in Q*vector(ZZ,v)]))for v in vs]
 tables.append(dict(linear=[list(map(int,r))for r in Q],compact=[list(map(int,r))for r in C],residue_extension=[list(map(int,r))for r in B],full84=[list(map(int,r))for r in F],puncture_permutation=perm,deck_seams=shifts,lifted_basepoint_displacement=list(map(str,T-Q*T)),nonzero_extension_entries=len(B.dict())))
mult=[];count=0
for a in range(8):
 row=[]
 for b in range(8):
  c=qs.index(qs[a]*qs[b]);row.append(c);assert out[a]*out[b]==out[c]
  assert (T-qs[a]*T)+qs[a]*(T-qs[b]*T)==T-qs[c]*T
  for j in range(81):
   jb=tables[b]['puncture_permutation'][j];assert tables[a]['puncture_permutation'][jb]==tables[c]['puncture_permutation'][j]
   assert vector(ZZ,tables[a]['deck_seams'][jb])+qs[a]*vector(ZZ,tables[b]['deck_seams'][j])==vector(ZZ,tables[c]['deck_seams'][j]);count+=1
 mult.append(row)
# Original shear formula provides an independent anchor to the 402 marking.
M=identity_matrix(ZZ,4);M[0,2]=M[1,3]=3;C=M.inverse().T;B=matrix(ZZ,80,4,lambda a,i:-floor(sum(C[j,i]*vs[a+1][j]for j in range(4))/3+QQ(1)/6));old=json.load(open(R/'campaign-code/theory402/integral-history/marked-residue-extension-v1.json'));assert B==matrix(ZZ,old['residue_extension_block'])
# Rational averaged complement exists, but the current integral marking is not block diagonal.
H=sum((F.T*F for F in out),zero_matrix(ZZ,84));assert all(F.T*H*F==H for F in out);assert any(F.T*F!=identity_matrix(ZZ,84)for F in out)
result=dict(schema='Theory428OriginalAffineQ8Full84-v1',status='PASS',receiver='original U=T4 minus(T+(Z/3)^4/3); actual centered affine action, marked H_i atx_i=0 and80 positive residues excludingT',rows=tables,group_multiplication=mult,all64_full84_squares=True,all5184_deck_seams=True,original402_shear_formula_reconstructed=True,averaged_full84_Gram=[list(map(int,r))for r in H],fixed_euclidean_Gram_invariant=False,integral_average_Gram_invariant=True,tether='Basepoint0. Lift f_g(x)=T+Q_g(x-T) has displacement b_g=T-Q_gT and b_g+Q_g b_h-b_gh=0. Generic polygonal paths0→b_g avoid the discrete puncture lifts. Their composition triangles extend in the simply connected punctured R4; this supplies homotopy classes of based tethers, not original V singular tethers or arithmetic cells.',variance='Homology matrixF; cohomology pullbackF^T. pi3 cube generator(j,e) maps to(perm_gj,Q_ge+seam_gj) with positive orientation. pi4 same modulo2. Cups on compactification transform by exteriorQ^T; degree3 residues remain explicit.',guard='The full actual affine action and its chosen marked metric are new declared structures. Not the original arithmetic action, original Work2 weightedmetric, all singularVtethers, C49 algebraic correspondence or global nextk cocycle.',automatic_promotions=0)
(D/'affine-q8-full-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS64full84,5184deckseams,actualshearanchor',flush=True)
