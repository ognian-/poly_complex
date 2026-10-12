"""Changed clique, actual native chains, coupled Heisenberg bundle and AS cover."""
from pathlib import Path
from itertools import permutations,product
from collections import Counter
from fractions import Fraction as Q
import sys,json
from sage.all import matrix,ZZ,QQ,vector
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
# Three clique-supported triangles on a common retained edge, all simple circuits.
edges={'b':(2,0),'a':(0,1),'d':(2,1),'c':(0,3),'e':(2,3),'f':(0,4),'g':(2,4)};lookup={frozenset(v):k for k,v in edges.items()};circuits=[]
for n in range(3,6):
 for vs in permutations(range(5),n):
  if vs[0]!=min(vs)or not all(frozenset((vs[i],vs[(i+1)%n]))in lookup for i in range(n)):continue
  w=[];bd=Counter()
  for i,u in enumerate(vs):
   v=vs[(i+1)%n];k=lookup[frozenset((u,v))];sg=1 if edges[k]==(u,v)else-1;w.append([k,sg]);bd[v]+=1;bd[u]-=1
  assert not any(bd.values());circuits.append(dict(vertices=vs,word=w))
assert len(circuits)==12

# Every defining/reverse triangle relator reduced only by its clique commutation.
def inverse(w):return [(g,-s) for g,s in reversed(w)]
commuting={frozenset(('b',k)) for k in ('a','c','f')}
sub={k:[(k,1)] for k in ('a','b','c','f')}
sub.update({r:[('b',1),(k,1)] for r,k in [('d','a'),('e','c'),('g','f')]})
def expand(w):return sum((sub[g] if s==1 else inverse(sub[g]) for g,s in w),[])
def legal_reduce(w):
 w=list(w);trace=[]
 while w:
  moved=False
  for i,(g,s) in enumerate(w):
   for j in range(i+1,len(w)):
    if w[j]==(g,-s) and all(frozenset((g,h)) in commuting for h,_ in w[i+1:j]):
     for k in range(j-1,i,-1):
      assert frozenset((w[k][0],w[k+1][0])) in commuting
      trace.append(dict(move='clique-commutation',position=k,letters=w[k:k+2]));w[k],w[k+1]=w[k+1],w[k]
     trace.append(dict(move='adjacent-cancellation',position=i,letters=w[i:i+2]));del w[i:i+2];moved=True;break
   if moved:break
  if not moved:break
 return w,trace
traces=[]
for r,k in [('d','a'),('e','c'),('g','f')]:
 for w in [[('b',1),(k,1),(r,-1)],[(r,-1),(k,1),('b',1)]]:
  z=expand(w);remaining,trace=legal_reduce(z);assert not remaining;traces.append(dict(original=w,expanded=z,trace=trace))
assert legal_reduce([('a',1),('c',1),('a',-1),('c',-1)])[0]

# Explicit chain map of the resulting Z x F3 presentation into original X3.
loops={k:C.coordinate_inclusion(1,{(axis,):1})for k,axis in [('b',0),('a',1),('c',2),('f',3)]};surfaces={k:C.coordinate_inclusion(2,{(0,axis):1})for k,axis in [('a',1),('c',2),('f',3)]}
assert all(not C.boundary(1,z)for z in loops.values())and all(not C.boundary(2,z)for z in surfaces.values())
def enc(z):return [[int(i),int(v)]for i,v in sorted(z.items())]
# Actual nonproduct bundle: Heisenberg automorphism fixes center, shearsabelianization.
def mul(a,b):return(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
def phi(a,k=1):return(a[0]+k*a[1],a[1],a[2]+k*a[1]*(a[1]+1)//2)
for a,b in product(product(range(-1,2),repeat=3),repeat=2):assert phi(mul(a,b))==mul(phi(a),phi(b))
for a in product(range(-2,3),repeat=3):assert phi(phi(a),-1)==a
# Normalized bar differential (inhomogeneous trivial coefficients).
def barbd(gs):
 out=Counter();n=len(gs)
 if not n:return {}
 out[gs[1:]]+=1;out[gs[:-1]]+=(-1)**n
 for i in range(n-1):out[gs[:i]+(mul(gs[i],gs[i+1]),)+gs[i+2:]]+=(-1)**(i+1)
 return {k:v for k,v in out.items()if v}
barrows=[]
for gs in [((1,0,0),(0,1,0)),((1,0,0),(0,1,0),(0,0,1)),((1,1,1),(-1,0,0),(0,1,0))]:
 lhs=barbd(tuple(phi(g)for g in gs));rhs={tuple(phi(g)for g in h):v for h,v in barbd(gs).items()};assert lhs==rhs;barrows.append(dict(input=gs,image=[phi(g)for g in gs],boundary_square=True))
# Actual AS equationschar3 y^3-y=t,z^3-z=t^2; nonzero reducedpoleordersproveindependence.
aschars=[dict(a=a,b=b,pole_order=2 if b else 1,conductor=3 if b else 2)for a,b in product(range(3),repeat=2)if(a,b)!=(0,0)];different=sum(x['conductor']for x in aschars);assert different==22
P=matrix(ZZ,[[0,0,1],[1,0,0],[0,1,0]]);W=matrix(ZZ,[[0,-1],[1,-1]]);A=P.tensor_product(matrix.identity(ZZ,2));B=matrix.identity(ZZ,3).tensor_product(W);N=sum((A**a*B**b for a,b in product(range(3),repeat=2)),matrix.zero(ZZ,6,6));assert not N
# Affine source cocycles: k=3,5 free; evenkhas genuineorder2fixedpoints.
T=matrix(ZZ,[[-1,-1,-1,0],[2,1,1,0],[0,0,1,0],[0,0,0,1]]);L=T.inverse();bb=vector(QQ,[-1,0,2,0]);ee=vector(QQ,[0,0,0,1]);deck=[]
for k in(2,3,5):
 t=(bb+k*ee)/4;tests=[]
 for j in(1,2,3):
  v=sum((L**i*t for i in range(j)),vector(QQ,[0]*4));obstruction=[v[2],v[3]];fixed=all(x in ZZ for x in obstruction)
  witness=None
  if fixed:
   n=vector(QQ,[0,0,v[2],v[3]]);x=(matrix.identity(QQ,4)-L**j).solve_right(v-n);assert (matrix.identity(QQ,4)-L**j)*x==v-n;witness=list(map(str,x))
  tests.append(dict(power=j,translation=list(map(str,v)),fixed_point=fixed,witness=witness))
 u,v=1,2;extension=QQ(2*u+k*v)/4
 deck.append(dict(k=k,affine_translation=list(map(str,t)),powers=tests,free_order4_action=not any(x['fixed_point']for x in tests),integral_character=dict(on_translations=[0,0,u,v],on_affine_generator=str(extension),extends=extension in ZZ),primitive_xi_extension_obstructed=(k%4!=0)))
out=dict(schema='Theory386GroupSourceAdapters-v1',circuits=dict(edges=edges,all_oriented_simple_circuits=circuits,oriented_count=12,triangle_count=6,outer_cycle_count=6),Tietze=dict(relator_traces=traces,tree=['a','b','c','f'],eliminated_definitions={'d':'b*a','e':'b*c','g':'b*f'},result='<a,b,c,f|[a,b],[b,c],[b,f]> = Z(b) xF3(a,c,f)',all_legal_moves='Eachaddedthirdcliqueeliminationusesitsownorientedtriangleandreverse, henceonly[b,f]commutation;oldtwocliquerelatorsretain theirliteraltraces.',augmentation_degree0_section=None,section_residual='Nochainsectionfortheoriginalclass3augmentationisproducedbytheseTietzemoves.'),native_chain_map=dict(receiver='original3-subdividedX3; actualaddressedcoordinatecirclesand2tori',degree1={k:enc(z)for k,z in loops.items()},degree2={k:enc(z)for k,z in surfaces.items()},central_b_maps_to_axis=0,free_history_abelianization_loss='[a,c] maps0inpi1X3; use diagonalmaptoQ(historyinF570)xX3 toretainitfaithfully.',no_H3_producer='SourceZxF3hasnoH3; no84topperiodobserveridentified.'),coupled_bundle=dict(fibre='orientedcompactHeisenbergN_H',base='QxX3',monodromy='rho(g)=phi^ell(g), ell firstretainedfreehistoryabeliancharacter',phi='(x,y,z)->(x+y,y,z+y(y+1)/2)',actual_lattice_preserved=True,nonproduct_monodromy_on_H1=[[1,1],[0,1]],orientation_jacobian=1,center_preserved=True,bar_chain_checks=barrows,history_injection='SectionatidentityofN_Hgivessplitpi1extensionHeis semidirect_pi1(QxX3), retainingallreducedhistoryandpuncturebaseaddresses.',Gysin='Oriented3fiber;pullbackofmappingtorusvolumeclassrestrictstointegralgenerator;pi_!u=1.',not_original_history_into_Heisenberg=True),Artin_Schreier=dict(field='F3(t)',equations=['y^3-y=t','z^3-z=t^2'],independence='Every nonzeroF3linearcombinationhaspoleorder1or2atinfinity, whereasf^3-fhaspoleorderdivisible3wheneveritpoles.',degree=9,group='(Z/3)^2',characters=aschars,different_degree=different,genus=3,actual_H1_Q2_dimension=6,representation_model_A=[list(r)for r in A.rows()],representation_model_B=[list(r)for r in B.rows()],norm_on_model_zero=True,model_authority='characterreconstructionoverQ2;notanexplicitintegralgeometricbasis',regular_norm_coefficient=9,coefficient_guard='9invertibleoverZ2;notinchar3. OriginalintegralX3receivercomparisonnotproduced.'),affine=deck,automatic_promotions=0,native_composable=False)
(D/'group-source-adapters-v1.json').write_text(json.dumps(out,default=int,indent=2));print('12circuits,4nativeloops,3native2tori,coupledbundle,ASgenus3,affinefixedpointchecks')
