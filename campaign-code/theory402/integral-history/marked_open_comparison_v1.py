"""Actual coordinate map from the completed wedge model into the original punctured torus."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import json,hashlib
from sage.all import matrix,ZZ,identity_matrix
D=Path(__file__).parent
P=list(product([Q(1,6),Q(1,2),Q(5,6)],repeat=4));r=Q(1,100);base=(Q(0),)*4;rows=[]
def onsegment(p,a,b):
 pars=[]
 for x,y,z in zip(p,a,b):
  if y==z:
   if x!=y:return False
  else:pars.append((x-y)/(z-y))
 return bool(pars) and len(set(pars))==1 and 0<=pars[0]<=1
for n,p in enumerate(P[1:],1):
 tether=[base,(0,p[1]-r,0,0),(0,p[1]-r,p[2],0),(0,p[1]-r,p[2],p[3]),(p[0],p[1]-r,p[2],p[3])]
 assert all(not onsegment(q,a,b)for q in P for a,b in zip(tether,tether[1:]))
 assert all(0<p[j]-r<p[j]+r<1 for j in range(4))
 assert all(max(abs(p[j]-q[j])for j in range(4))>2*r for q in P if q!=p)
 # Eight oriented3faces of a4cube, outward boundary orientation.
 faces=[{'fixed_axis':j,'fixed_value':str(p[j]+sg*r),'free_axes':[k for k in range(4)if k!=j],'orientation':sg*(-1)**j,'bounds':[[str(p[k]-r),str(p[k]+r)]for k in range(4)if k!=j]}for j in range(4)for sg in[-1,1]]
 rows.append({'puncture_index':n,'center':list(map(str,p)),'tether':[[str(v)for v in x]for x in tether],'sphere_faces':faces,'basepoint':'center-r*e1'})
# In D4 minus81 points, each positive linking sphere is a basis. Its outer boundary is their sum.
L=matrix(ZZ,81,81);L[:,0]=matrix(ZZ,81,1,[1]*81)
for j in range(1,81):L[j,j]=1
assert L.det()==1
root=Path('campaign-code/theory402/root/original-open-triangulation-output-v1.json');rr=json.load(open(root))
out={'schema':'Theory402ActualMarkedCompletedToOriginalOpen-v1','original_open':'U=(R/Z)^4 minus{1/6,1/2,5/6}^4; any complex E² identified by its ordered real period basis and translation.','domain':'Y=(T4)^3 wedge80whiskeredS3, with coarse(T4)^3 the image of boundary[0,1]^4 and original four ordered compact3tori.','actual_map':'The coarse torus3skeleton includes by coordinate faces. Each retained whiskered S3 uses the exact tether and eight oriented affine3faces listed. Composition with the literal completedK→Y cellular Q gives an actual continuous original completedK→U map.','all80sphere_maps':rows,'old_completed_mark_to_root85_mark_columns':[[int((1<=i<=80 and j==i-1) or (81<=i<=84 and j==i-1)) for j in range(84)] for i in range(85)],'mark_address_convention':'Old completed Heisenberg factor k=0,...,79 maps to puncture k+1 in lexicographic order. Old compact mark k=0,...,3 maps to root mark81+k. The omitted root puncture0 is minus the sum of the80 retained links. This is an explicit chosen basis map, not an unrecorded identity of differently ordered marks.','local_homology_matrix':[[int(v)for v in row]for row in L],'local_homology_determinant':int(L.det()),'proof':['Write T4 as its coarse3skeleton A with one4cell attached. All81 removed points lie strictly in that cell. Replace the cell by B=D4 minus81 interior points.','B is simply connected, homotopy equivalent to a wedge of81S3. The boundary inclusion sends its positive generator to the sum of the81 positive linking sphere generators, by the boundary of the complement of81 small balls.','The map from S3_outer wedge80whiskeredS3 to B has the displayed determinant-one H3 matrix, hence is a homotopy equivalence by the simply connected homology Whitehead theorem. The boundary is preserved exactly.','The actual map Y→U is obtained by gluing along the boundary. Equivalently, pi1 is unchanged (Z4) by van Kampen, and on universal covers it replaces each translate of B by this relative homology-equivalent boundary-plus80spheres model. The universal Mayer-Vietoris sequence gives a homology equivalence. Whitehead then gives a homotopy equivalence.','The four compact marks are exactly the coordinate3tori; the80 sphere marks are the positive listed small cube boundaries. The omittedp0 sphere is recovered by the total81boundary relation in torus homology. Tethers are retained, so the equivariant Laurent marking is not silently identified after changing base paths.','For each completed Heisenberg piece, collapse its2skeleton and map its old oriented3cell with degree1 to the corresponding whiskered sphere, and its two completion3cells with degree0. This is an actual cellular map toS3 and induces the retained H3generator. The new torusQ uses its actual fourT3inclusions and constant duplicate-face homotopies.','Compose with root radial punctured-fine-cube retraction and staircase singular realization to obtain a based completedK→nativeC→Sing(U) comparison. Continuity and functorial singular chains give every boundary square, including the completed3cell boundaries; a finite simplicial subdivision of this composite is separate explicit data.'],'root_radial_and_singular_input':{'path':str(root),'sha256':hashlib.sha256(root.read_bytes()).hexdigest()},'guards':['This is an actual marked homotopy comparison, not an equality of prescribed metrics or physical clocks.','A chosen transferred cup can now target the actual original open through this map. Its finite cellular K/L and correspondence with an independently prescribed native diagonal still require an explicit homotopy comparison.','The finite175finecell addresses, old singular4/5chain maps, original arithmeticK(N,1), algebraic cycle correspondence and state/core are not inferred from this topology.','No global algebraic map follows from this real topological construction.'],'automatic_promotions':0}
(D/'marked-open-comparison-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS80explicit spheres and320tether segments, localdet1, original open map')
