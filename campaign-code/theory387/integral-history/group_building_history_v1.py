from pathlib import Path
from itertools import product,permutations,combinations
from collections import Counter
from fractions import Fraction as Q
import json,gzip,sys
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing,binomial
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
# Actual edge extension in Q2 apartment/building, with all three incident chambers.
LA=matrix(QQ,[[2,0,0],[0,1,0],[0,0,1]]);LB=matrix(QQ,[[2,0,0],[0,2,0],[0,0,1]])
LC=matrix(QQ,[[4,0,0],[0,2,0],[0,0,1]]);LD=matrix(QQ,[[4,0,2],[0,2,0],[0,0,1]]);O=2*matrix.identity(QQ,3)
assert all(all(q in ZZ for q in (L.inverse()*(2*LA)).list()) and all(q in ZZ for q in (LB.inverse()*L).list())for L in(LC,LD,O))
g=matrix(QQ,[[1,0,2],[0,1,0],[0,0,1]]);cocycle=LD.inverse()*g*LC;assert all(q in ZZ for q in cocycle.list())and cocycle.det()==1
# Reverse seam cocycle inverse, loop product identity; g swaps two new vertices up to lattice basis.
back=LC.inverse()*g*LD;assert all(q in ZZ for q in back.list())and abs(back.det())==1
B1=matrix(ZZ,[[1,1,0,0],[0,0,1,1]]);B2=matrix(ZZ,[[-1,0],[1,0],[0,-1],[0,1]]);assert B1*B2==0 and B1.rank()==B2.rank()==2
sigma1=matrix(ZZ,[[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]]);sigma0=matrix(ZZ,[[0,1],[1,0]]);assert B1*sigma1==sigma0*B1 and sigma1*B2==B2*sigma0
idx=[]
for n in(1,2,3):
 L=matrix.diagonal(QQ,[QQ(2)**n,QQ(2)**(-n),1]);intersection=matrix.diagonal(QQ,[QQ(2)**n,1,1]);a=abs(intersection.det());b=abs((L.inverse()*intersection).det());assert a==b==2**n;idx.append({'n':n,'rational_cocharacter_lattice':[list(map(str,r))for r in L],'two_lattice_indices':[int(a),int(b)]})
# Changed overlapping-cycle graph: K4 on vertices0..3 and a new triangle sharing edge02.
edges={};letters=iter('abcdefgh')
for e in list(combinations(range(4),2))+[(0,4),(2,4)]:edges[next(letters)]=e
lookup={frozenset(e):k for k,e in edges.items()};circuits=[]
for n in range(3,6):
 for vs in permutations(range(5),n):
  if vs[0]!=min(vs)or not all(frozenset((vs[i],vs[(i+1)%n]))in lookup for i in range(n)):continue
  w=[(lookup[frozenset((vs[i],vs[(i+1)%n]))],1 if edges[lookup[frozenset((vs[i],vs[(i+1)%n]))]]==(vs[i],vs[(i+1)%n])else-1)for i in range(n)];bd=Counter()
  for g,s in w:bd[edges[g][1]]+=s;bd[edges[g][0]]-=s
  assert not any(bd.values());circuits.append({'vertices':vs,'word':w})
# Retain graph fundamental free generators via tree(01,02,03,04); five?E8,V5 rank4.
tree=[lookup[frozenset((0,i))]for i in range(1,5)];chords=[g for g in edges if g not in tree];assert len(chords)==4
loops={g:C.coordinate_inclusion(1,{(i,):1})for i,g in enumerate(chords)};assert all(not C.boundary(1,z)for z in loops.values())
# Clique nerve adds triangle012 to previously independent triangles; relation among oriented triangle boundaries computed literally.
triangles=[(0,1,2),(0,1,3),(0,2,3),(1,2,3),(0,2,4)];E=list(edges)
def triword(vs):return next(z['word']for z in circuits if z['vertices']==vs)
T=matrix(ZZ,len(E),len(triangles),{(E.index(g),j):s for j,t in enumerate(triangles)for g,s in triword(t)});K=T.right_kernel_matrix();assert K.nrows()==1 and K*T.transpose()==0
# Degree0 augmentation section exists literally after selected vertex, not canonically/naturally under all automorphisms.
aug=matrix.ones(ZZ,1,5);sec=matrix(ZZ,5,1,[1,0,0,0,0]);assert aug*sec==matrix.identity(ZZ,1)
# Full integral Heisenberg orientation 3-cocycle with explicit polynomial coboundary computation.
R=PolynomialRing(QQ,names=['x','y','z','a','b','c','u','v','w']);x,y,z,a,b,c,u,v,w=R.gens();gg=(x,y,z);hh=(a,b,c);kk=(u,v,w)
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def phi(g):return(g[0]+g[1],g[1],g[2]+g[1]*(g[1]+1)/2)
def ori(g,h,k):return g[0]*h[2]*k[1]+g[0]*(g[0]-1)/2*h[1]*k[1]
# Four-variable formal boundary in 12 vars for exact cocycle.
R4=PolynomialRing(QQ,12,'q');q=R4.gens();g4=[q[3*i:3*i+3]for i in range(4)];aa,bb,cc,dd=g4;boundary=ori(bb,cc,dd)-ori(mul(aa,bb),cc,dd)+ori(aa,mul(bb,cc),dd)-ori(aa,bb,mul(cc,dd))+ori(aa,bb,cc);assert boundary==0
delta=ori(phi(gg),phi(hh),phi(kk))-ori(gg,hh,kk)
# All integer-valued binomial two-cochains of total degree<=4, normalized at either identity.
def exponent_vectors(n,k):
 if k==1:yield(n,);return
 for i in range(n+1):
  for t in exponent_vectors(n-i,k-1):yield(i,)+t
exps=[e for n in range(2,5)for e in exponent_vectors(n,6)if sum(e[:3])and sum(e[3:])]
def bc(e,g,h):
 o=R(1)
 for d,t in zip(e,g+h):
  for j in range(d):o*=t-j
  o/=__import__('math').factorial(d)
 return o
def cob(e):return bc(e,hh,kk)-bc(e,mul(gg,hh),kk)+bc(e,gg,mul(hh,kk))-bc(e,gg,hh)
pols=[cob(e)for e in exps];monos=sorted(set(delta.monomials()).union(*(set(p.monomials())for p in pols)));mat=matrix(QQ,len(monos),len(pols),[[p.monomial_coefficient(m)for p in pols]for m in monos]);rhs=vector(QQ,[delta.monomial_coefficient(m)for m in monos]);sol=mat.solve_right(rhs);assert mat*sol==rhs
integ=all(t in ZZ for t in sol);cor=sum((t*bc(e,gg,hh)for t,e in zip(sol,exps)),R(0));assert sum((t*p for t,p in zip(sol,pols)),R(0))==delta
terms=[{'binomial_exponents':e,'coefficient':str(t)}for e,t in zip(exps,sol)if t]
print('orientation correction',len(terms),'integer binomial',integ,flush=True)
# cup projection to actual original X3 periods only through abelianization; central bracket kills there.
zero_word=[chords[0],chords[1],'-'+chords[0],'-'+chords[1]]
out={'schema':'Theory387BuildingHistoryAndNerve-v1','building':{'edge_lattices':[[list(map(str,r))for r in L]for L in(LA,LB)],'new_vertices':[[list(map(str,r))for r in L]for L in(LC,LD)],'new_chambers':[['A','B','C'],['A','B','D']],'old_chamber':['A','B','O'],'parabolic_transition':[list(map(str,r))for r in g],'frame_cocycle':[list(map(str,r))for r in cocycle],'reverse_frame':[list(map(str,r))for r in back],'coefficient_action':'For the displayed congruence element g=I+2E13, reduction mod2 is identity and inherited parabolic sign=+1; it permutes C,D. Whole old parabolic orbit outside this chosen edge stabilizer is not claimed.','relative_d1':[list(r)for r in B1],'relative_d2':[list(r)for r in B2],'relative_homology':[0,0,0],'rational_framed_cocharacters':idx,'missing_twisted_lattice_operand':'A globally compatible boundary map for a cocompact/finite-covolume twisted lattice; this edge-star extension and rational cocharacter family do not prove arithmeticity.'},'circuits':{'edges':edges,'oriented_simple_circuits':circuits,'count':len(circuits),'tree':tree,'four_free_chords':chords,'actual_original_X3_loops':{g:[[int(i),int(v)]for i,v in sorted(z.items())]for g,z in loops.items()},'zero_abelian_shadow_word':zero_word,'history_retained_via_diagonal':'Map into F4(history) times originalX3; projection to originalX3 kills commutator. No native map sends free nonabelian history injectively into abelian pi1X3.'},'changed_clique_nerve':{'triangles':triangles,'signed_boundary':[list(r)for r in T],'oriented_triangle_dependency':[list(r)for r in K],'degree0_augmentation':list(aug.row(0)),'chosen_section':list(sec.column(0)),'constant_endpoint_sections':'I0(v)=v tensor0, I1(v)=v tensor1; augmentations both1. Their difference d(v tensor[01]) exactly.','all_monotone_maps':'For nerve N(P) of vertex ordered simplex, degeneracies repeat vertices; normalized repeated cells vanish. Section at vertex0 is compatible only with monotone maps preserving0, not all maps.','naturality_hostile':'Constant map0 and constant map4 cannot preserve the same chosen degree0 vertex section; no automorphism-invariant integral augmentation section of five-point permutation module since invariant sums divisible5.'},'heisenberg_orientation':{'multiplication':'(x,y,z)*(a,b,c)=(x+a,y+b,z+c+x*b)','integral_3cocycle':str(ori(gg,hh,kk)),'cocycle_boundary_exact_zero':True,'monodromy':'phi(x,y,z)=(x+y,y,z+y(y+1)/2)','monodromy_difference':str(delta),'two_cochain_correction':str(cor),'integer_valued_binomial_coefficients':terms,'integral_binomial_basis_proved':integ,'orientation_normalization':'Standard signed central insertion c(z,g,h)-c(g,z,h)+c(g,h,z) equals -x(g)y(h). Thus the integral edge image is primitive -x cup y. With u=-[c] and the positive central orientation, fibre integration sends u to1; use -b as its monodromy correction.','geometric_bundle':'Mapping torus of actual lattice-preserving Heisenberg nilmanifold phi, pulled back along retained free-history exponent character. The displayed cochain correction glues the 3class integrally when all binomial coefficients are integral.','metric_hostile':'Monodromy on H1 is unipotent [[1,1],[0,1]], and M^T M != I. Euclidean product heat/metric does not descend as an isometric bundle metric; a varying compatible metric remains a separate construction.'},'automatic_promotions':0}
(D/'building-history-nerve-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('building relative acyclic; graph circuits',len(circuits),'orientation',len(terms))
