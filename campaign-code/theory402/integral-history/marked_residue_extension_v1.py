from sage.all import *
from itertools import product,combinations
from pathlib import Path
import json
D=Path(__file__).parent;S=list(product([QQ(1)/6,QQ(1)/2,QQ(5)/6],repeat=4));M=identity_matrix(ZZ,4);M[0,2]=3;M[1,3]=3
# H_i is coordinate hyperplane x_i=0 with orientation PD dx_i.
# f(H0) is graph x0=3x2-3/2; f(H1) similarly x1=3x3-3/2.
# The signed intersection with the literal swept 4-chain is exact.
def signed_crossings(x,a):
 vals=[]
 for k in range(-5,6):
  if a and 0<(x+k)/a<1:vals.append((k,1 if a>0 else-1))
 return sum(s for k,s in vals),vals
B=matrix.zero(ZZ,80,4);intersections=[]
for j,p in enumerate(S):
 counts=[]
 for i,k in[(0,2),(1,3)]:
  a=3*p[k]-QQ(3)/2;n,raw=signed_crossings(p[i],a);assert n==3*p[k]-QQ(3)/2;counts.append(n)
  intersections.append({'puncture':j,'compact_cycle':i,'normal_displacement':str(a),'oriented_intersections':raw,'coefficient':n})
 if j:
  B[j-1,0]=counts[0]+1;B[j-1,1]=counts[1]+1
C=M.inverse().transpose();assert C==matrix(ZZ,[[1,0,0,0],[0,1,0,0],[-3,0,1,0],[0,-3,0,1]])
F=block_matrix([[C,matrix.zero(ZZ,4,80)],[B,identity_matrix(ZZ,80)]]);assert F.det()==1 and(F-identity_matrix(ZZ,84))**2==0
assert B!=0;assert B*C==B
# Inverse and nth powers retain all residue corrections, not just compact coordinates.
checks=[]
for n in[-7,-1,2,7]:
 expected=identity_matrix(ZZ,84)+n*(F-identity_matrix(ZZ,84));assert F**n==expected;checks.append(n)
# Full marked Euclidean Gram in this declared integral marking (original Work2 weights are separate).
G=F.transpose()*F;assert G!=identity_matrix(ZZ,84) and G.det()==1
out={'schema':'Theory402OriginalFixedOpenResidueExtension-v1','receiver':'U=(R/Z)^4 minusS, S={(1/6,1/2,5/6)^4}, underlying actual complexopenE²minus(T+E²[3])','map':'f(x)=T+M(x-T), M02=M13=3','marking':'H_i={x_i=0}, oriented byPDdx_i, and positively oriented small linkingS_p^3 for p!=p0=(1/6)^4. The relation sum_p S_p=0 eliminatesS_p0.','compact_H3_action':[[int(v)for v in r]for r in C.rows()],'residue_extension_block':[[int(v)for v in r]for r in B.rows()],'full_H3_homology_action':[[int(v)for v in r]for r in F.rows()],'cohomology_pullback':'transpose(full_H3_homology_action), with exact dual marking','intersection_checks':intersections,'geometric_chain_proof':'ForH0 useW(s,x1,x2,x3)=(s*(3x2-3/2),x1,x2,x3) moduloZ4; forH1 use its signedcoordinate analogue. The face pairx2=0,1 gives+3H2 inboundary, so dW=fH0-H0+3H2. Removing oriented small balls at intersections gives fH0=H0-3H2+sum_p(j2-1)S_p. EliminatingS_p0 converts coefficients toj2. SimilarlyfH1=H1-3H3+sum_p j3 S_p. H2,H3 map by translations within themselves. Each sphere is fixed inhomology bythepositive local derivative.','power_parameters_checked':checks,'nilpotent_index_two':True,'determinant':1,'marking_Gram_changed':True,'hostile':'The blockdiagonal compact-plus-residue map has zeroB and disagrees onH0 andH1. Determinant1 doesnot preserve the full markedGram.','guards':['The marking is explicitly chosen, not a canonical mixed-Hodge splitting. Changing compact cycles changesB by an integral coboundary.','The sweptchain is used as a singular chain with all seamfaces; the interpolating shear isnot claimed to be a fixedlattice isotopy.','No actual Work2weighted metric, sourceforce/stateclock or singularcompleted-cell identification follows from this markedtopological action.'],'automatic_promotions':0};(D/'marked-residue-extension-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE actual84by84 residueextension with',sum(1 for v in B.list()if v),'nonzeroentries',flush=True)
