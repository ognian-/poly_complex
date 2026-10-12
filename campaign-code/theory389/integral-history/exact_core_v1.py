"""Changed receiver-local computations for Theory389; advisory, no promotion."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing
import json,gzip,hashlib
D=Path(__file__).parent

def save(name,x):
 p=D/(name+'.json');p.write_text(json.dumps(x,default=lambda z:int(z) if z in ZZ else str(z),sort_keys=True,indent=2)+'\n');print(name,flush=True)
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def vertices(t):
 out=[(0,0,0)];cur=out[0]
 for g in t:cur=mul(cur,g);out.append(cur)
 return out
old=json.load(gzip.open('campaign-code/theory388/integral-history/heisenberg-cycle-v1.json.gz','rt'))
C=old['normalized_bar_cycle'];simp=[];bd=Counter()
for r in C:
 vs=vertices(r['triple']);J=matrix(QQ,[vector(QQ,v)-vector(QQ,vs[0]) for v in vs[1:]]).transpose();integral=J.det()/6
 faces=[]
 for i in range(4):
  vv=vs[:i]+vs[i+1:]
  if i==0:
   h=r['triple'][0];standard=vertices(r['triple'][1:]);assert vv==[mul(h,v) for v in standard]
   faces.append({'face':i,'left_translation':h,'standard_vertices':standard})
  else:faces.append({'face':i,'vertices':vv})
 simp.append({'bar':r['triple'],'coefficient':r['coefficient'],'vertices':vs,'signed_normalized_volume':str(r['coefficient']*integral),'faces':faces})
vol=sum(QQ(r['signed_normalized_volume'])for r in simp);assert vol==1
# Left affine deck maps have determinant one for every symbolic group element.
R=PolynomialRing(QQ,'a,b,c,x,y,z');a,b,c,x,y,z=R.gens();deck=matrix(R,[[1,0,0],[0,1,0],[0,a,1]]);assert deck.det()==1
# Ordered Work2 original pi1 is Z4; any Heisenberg image is isotropic in (x,y).
# Rank <=1 horizontal image and central rank <=1 imply image Hirsch rank <=2.
for g,h in product([(1,0,0),(0,1,0),(1,1,0),(2,2,3)],repeat=2):
 assert mul(g,h)[2]-mul(h,g)[2]==g[0]*h[1]-g[1]*h[0]
save('heisenberg-geometric-straightening-v1',{'schema':'Theory389HeisenbergGeometricStraightening-v1','simplices':simp,'total_integral':str(vol),'proof':'Left translation (x,y,z)->(a+x,b+y,c+z+a*y) is affine with determinant1. Affine barycentric straightening is equivariant and respects all bar faces, so quotient gives a smooth-singular chain map. The lattice quotient has covolume1; integral1 therefore identifies the oriented fundamental class. This explicit singular cycle need not be a nonoverlapping cellular triangulation.','orientation':'dx wedge dy wedge dz positive. Under(t,u,v)=(x,z,y), dt wedge du wedge dv is negative; invariant positive form dt wedge dv wedge(du-t*dv)=dx wedge dy wedge dz.','all_abelian_original_maps_obstruction':'Every homomorphism Z4->H(Z) has commuting images, so horizontal vectors have pairwise determinant0, rank<=1; adding centre gives Hirschrank<=2 and H3 image0. A revised assignment on the unchanged abelian pi1 cannot preserve the fundamental3class. Need a genuinely nonabelian central-extension source/changed attaching2cells.','cellular_triangulation_supplied':False,'automatic_promotions':0})
# Symmetric augmentation and integral/profinite/Hilbert comparison.
levels=[]
for n in range(1,8):
 N=2**n;perm=matrix(ZZ,N,N,{(i^1,i):1 for i in range(N)});s=vector(QQ,[QQ(1)/N]*N);assert sum(s)==1
 Rn=matrix(ZZ,2*N,N,{(2*i+j,i):1 for i in range(N)for j in range(2)});Sn=Rn.transpose();assert Sn*Rn==2*matrix.identity(ZZ,N)
 levels.append({'n':n,'rank':N,'full_C2_power_invariant_augmentation_ideal':N,'invariant_section_denominator':N,'child_sum_after_replication_scalar':2,'normalized_density_to_measure_denominator':N})
# Binary swap extension cocycle, with augmentation section e0.
P=matrix(ZZ,[[0,1],[1,0]]);e0=vector(ZZ,[1,0]);c=P*e0-e0;assert c==vector(ZZ,[-1,1]);assert (P+matrix.identity(ZZ,2))*c==0
save('integral-limits-choices-v1',{'schema':'Theory389IntegralLimitsChoices-v1','levels':levels,'C2_connecting_cocycle':list(c),'cocycle_order':2,'proof':'For 0->I->Z[C2]->Z->0, delta(1)=swap(e0)-e0 generates H1(C2,I)=Z/2: I carries sign action, coboundaries are2I. No symmetric integral augmentation section; average exists overZ[1/2]. Chosen-child section integral but not equivariant. Full depth n regular(C2)^n orbit gives augmentation2^n.','characteristic2':'Sign equals trivial; sum/difference matrix rank1, symmetric projection cannot be formed.','limit_maps':'R duplicates function values, S sums child measures. SR=2I, so identity cylinder coordinates do not map the direct function system to the inverse measure system. OverQ, f atdepthn maps to measure coefficients2^-n*f and then SR normalization gives compatibility; overZ this is not an integral natural map. Dirac integral measures exist, but normalized Haar has2^-n coordinates.','hilbert_guard':'L2 completion uses normalized measure; conditional expectation isS/2, not the integralchildsum. R is an isometry only for levelnorm2^-n sum|f|².','CM11_guard':'Inverting2 kills theC2class but leaves an order5class nonzero:2 isunit modulo5. C5augmentation class and actualCM11 choice remain different lattices/producers.','automatic_promotions':0})
# New actual clique-supported nerve, all five vertices permuted freely by C5.
cells={d:list(combinations(range(5),d+1))for d in range(5)};bound={};action={}
for d in range(5):
 ix={s:i for i,s in enumerate(cells[d])};A=matrix.zero(ZZ,len(ix))
 for j,s in enumerate(cells[d]):
  moved=[(v+1)%5 for v in s];sg=(-1)**sum(moved[i]>moved[j]for i in range(len(moved))for j in range(i+1,len(moved)));A[ix[tuple(sorted(moved))],j]=sg
 action[d]=A;assert A**5==matrix.identity(ZZ,len(ix))
 if d:
  low={s:i for i,s in enumerate(cells[d-1])};bound[d]=matrix(ZZ,len(low),len(ix),{(low[s[:k]+s[k+1:]],j):(-1)**k for j,s in enumerate(cells[d])for k in range(d+1)})
  assert bound[d]*action[d]==action[d-1]*bound[d]
  if d>1:assert bound[d-1]*bound[d]==0
ranks=[int(bound[d].rank())for d in range(1,5)];assert ranks==[4,6,4,1]
# Explicit cone contraction at vertex0, not C5-equivariant.
h={}
for d in range(4):
 nxt={s:i for i,s in enumerate(cells[d+1])};h[d]=matrix(ZZ,len(nxt),len(cells[d]),{(nxt[(0,)+s],i):1 for i,s in enumerate(cells[d])if 0 not in s})
for d in range(1,4):assert bound[d+1]*h[d]+h[d-1]*bound[d]==matrix.identity(ZZ,len(cells[d]))
assert bound[1]*h[0]==matrix.identity(ZZ,5)-matrix(ZZ,5,5,{(0,i):1 for i in range(5)})
save('clique-free-vertex-resolution-v1',{'schema':'Theory389CliqueC5AugmentedResolution-v1','cells':cells,'boundaries':{d:[list(r)for r in B]for d,B in bound.items()},'action':{d:[list(r)for r in A]for d,A in action.items()},'ordinary_augmented_exact':True,'boundary_ranks':ranks,'integral_chosen_vertex_contraction':{d:[list(r)for r in H]for d,H in h.items()},'no_fixed_vertex':True,'invariant_augmentation_image_ideal':5,'minimum_symmetric_denominator':5,'connecting_cocycle':[ -1,1,0,0,0],'connecting_class_order':5,'proof':'CompletegraphK5 hascliquecomplexDelta4. Augmentedchaincomplex exact by explicitcone contraction; C5cyclesallvertices. Invariant0chains are multiples of(1,1,1,1,1), augmentation5. Chosenvertexintegralsection isnotC5equivariant. Coneaverage over5 givesrationalequivariantcontraction. This is a genuine no-fixed-vertex replacement; its geometric barycentre is fixed, so the action is not free on the entire space.','automatic_promotions':0})
# Nonperfect scalar direct sum compared with the same Witt H0 summand.
trunc=[]
for n in range(1,9):
 v=[int(3**j%(3**n))for j in range(n+2)];prev=[int(3**j%(3**(n-1)))for j in range(n+2)]if n>1 else[]
 if n>1:assert [v0%(3**(n-1))for v0 in v]==prev
 trunc.append({'n':n,'entries':v,'support':list(range(n))})
save('nonperfect-witt-limit-defect-v1',{'schema':'Theory389NonperfectWittLimitDefect-v1','scalar_input':'M=direct_sum_{j>=0}Z3, flat and nonperfect in degree0','receiver':'The underlying H0 coefficient family W_n(k)^2 of the saved specialized Witt system; restrict constants Z/3^n -> W_n(k) and onecoordinate. Algebraic coefficient-module comparison is calculated explicitly; no compatible splitting of the full solid complexes is asserted.','left':'direct_sum_j Z3','right':'lim_n direct_sum_j Z/3^n = {a_j inZ3: for eachn, onlyfinitelymany a_j nonzero modulo3^n}','map':'coordinatewise inclusion, injective','cone':'Degree0 cokernel c0(Z3)/direct_sum Z3, with otherdegrees0 for this scalar coefficient receiver; ambient Bhat[3], Bhat/3 unchanged and not deleted.','nonzero_cokernel_witness':'a_j=3^j; its nthtruncation hasfinite support{0,...,n-1}, but fullsequence hasinfinite support.','truncations':trunc,'completed_variant':'3-adiccompletion of theleft yieldsright, so a completedtensor mayremove this algebraicdefect. The actualsolid/analytic realization and topology must be supplied; this calculation is not automatically a theorem about thattensor.','automatic_promotions':0})
# Genuine Artin-Schreier quotient calculation: invariant holomorphic forms.
# Genus3 plane quartic v^3-v=y^4-y^2 overF3. Holomorphic basisdy,v? adjointformsdegree<=1 / F_v=-1.
K=__import__('sage.all',fromlist=['GF']).GF(3);J0=matrix(K,[[1,1,0],[0,1,0],[0,0,1]])
# translationv->v+1 fixes dy,y dy and sendsvdy->vdy+dy.
A=matrix(K,[[1,0,1],[0,1,0],[0,0,1]]);assert A**3==matrix.identity(K,3);assert (A-matrix.identity(K,3)).rank()==1
B=matrix(K,[[1,1,0],[0,1,1],[0,0,1]]);assert B**3==matrix.identity(K,3) and A*B==B*A
assert matrix.block(K,[[A-matrix.identity(K,3)],[B-matrix.identity(K,3)]]).rank()==2
save('artin-schreier-hodge-marking-v1',{'schema':'Theory389ASHodgeMarking-v1','curve':'v^3-v=y^4-y^2 overF3','smoothness':'Affine derivative in v is-1. Homogenizedquartic F=V^3Z-VZ^3-Y^4+Y²Z² has uniqueinfinity[0:1:0], F_Z=V³ there nonzero. Smoothplanequartic, genus3.','actual_regular_differentials':['dy','y*dy','v*dy'],'reason':'Planequarticadjoints ofdegree1 dividedbyF_v=-1 yieldthese3forms; theyare independent anddimensiongenus3.','actual_deck_translation':'v->v+1,y->y; secondgenerator(y,v)->(y+1,v+y)', 'second_generator_Hodge_matrix':[list(map(int,r))for r in B], 'full_group_invariants_dimension':1, 'second_generator_norm_rank':int((matrix.identity(K,3)+B+B*B).rank()),'holomorphic_action_mod3':[list(map(int,r))for r in A],'invariants_dimension':2,'nilpotent_rank':1,'norm_matrix_mod3':[list(map(int,r))for r in matrix.identity(K,3)+A+A*A],'guard':'These are actualHodgeforms andone deckgenerator incharacteristic3, notaprime-to3 integral Tate/symplecticmarking. Mixedcharacteristiclift andl-adiccycles remainmissing; cannotidentify withthepreviousZ2[zeta3] model.','automatic_promotions':0})
