from pathlib import Path
from itertools import product,combinations
from collections import Counter
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing
import json,gzip,runpy,sys
D=Path(__file__).parent
# Original addressed signed chains; import definitions only, not prior experiments.
S=runpy.run_path('campaign-code/theory386/integral-history/signed_composition_v1.py');C,bdy=S['C'],S['bdy'];ch=[-1,1,1,1]
rects=[]
for m,n in[(2,5),(3,5)]:
 lifted=[];push=Counter()
 for i,j in product(range(3*m),range(3*n)):
  addr=C.cell_address((i%3,j%3,0,0),(0,1));coef=(-1)**(i//3);lifted.append({'universal_origin':[i,j,0,0],'deck':[i//3,j//3,0,0],'original_address':addr,'coefficient':coef});push[addr]+=coef
 v=vector(ZZ,S['cells'](2),dict(push));bd=bdy(2,ch)*v;assert len(lifted)==9*m*n
 # Check all lifted boundary addresses, before signed deck specialization.
 edges=Counter()
 for row in lifted:
  i,j,*_=row['universal_origin']
  for edge,coef in [(((i+1,j),1),1),(((i,j),1),-1),(((i,j+1),0),-1),(((i,j),0),1)]:edges[edge]+=coef
 assert sum(abs(c)for c in edges.values())==2*(3*m+3*n)
 rects.append({'exponents':[m,n],'nonempty_full_addressed_filling':lifted,'signed_specialization':[[i,int(a)]for i,a in enumerate(v)if a],'all_original_boundary':[[i,int(a)]for i,a in enumerate(bd)if a],'lifted_perimeter_edges':[[list(k[0]),k[1],a]for k,a in edges.items()if a],'relative_new_edge_2cell_boundary':[[1]],'relative_chain_contracting_homotopy':[[1]],'relative_connecting_chain_map':'new2cell maps to -boundary(rectangle) in originalC1; adjusted u edge maps to boundary(rectangle), cancelling exactly. Relative homology of elementary pair=0.','derived_mod2_all_addresses':[[i,int(a%2)]for i,a in enumerate(v)if a%2]})
assert not rects[0]['signed_specialization'] and rects[1]['signed_specialization']
# Signed left exterior/square-ideal construction on two interacting degree2relations.
def mul(A,B):
 out=Counter()
 for a,c in A.items():
  for b,d in B.items():
   e=tuple(a[i]+b[i]for i in range(3));sg=(-1)**sum(a[j]*b[i]for i in range(3)for j in range(i+1,3));out[e]+=sg*c*d
 return{e:c for e,c in out.items()if c}
def add(*ps):
 c=Counter()
 for p in ps:c.update(p)
 return{a:b for a,b in c.items()if b}
def scale(p,a):return{k:a*v for k,v in p.items()if a*v}
x,y,z=[{tuple(int(i==j)for i in range(3)):1}for j in range(3)];xy=mul(x,y);xz=mul(x,z);f=[add(scale(xy,6),scale(xz,2)),add(scale(xy,4),scale(xz,8))];squares=[mul(v,v)for v in[x,y,z]]
# Q row reduction uses inverse40 and is retained, not treated as integral operation.
R=matrix(ZZ,[[6,4],[2,8],[0,0]]);Sn,U,V=R.smith_form();assert [abs(a)for a in Sn.diagonal()]==[2,20]
Qinv=R[:2,:].inverse();assert R[:2,:]*Qinv==matrix.identity(QQ,2)
# All degree3 left products and literal square-ideal corrections, reduced only after signs.
mons=[(i,j,k)for i in range(4)for j in range(4-i)for k in [3-i-j]];gens=f+squares;leftcols=[mul(v,g)for g in gens for v in[x,y,z]];A=matrix(ZZ,len(mons),len(leftcols),[[p.get(m,0)for p in leftcols]for m in mons]);K=A.right_kernel_matrix().row_module().basis_matrix();assert A*K.transpose()==0
E=matrix(ZZ,1,6,[mul(v,g).get((1,1,1),0)for g in f for v in[x,y,z]]);eS,eU,eV=E.smith_form();assert abs(eS[0,0])==2
# Map both source degree2relation generators to actual signed beta; relation domain maps from coefficients.
alpha=vector(ZZ,[int((lambda v,I:I==(1,)and v[1]==2)(*C.decode_cell(1,a)))for a in range(S['cells'](1))]);beta=vector(ZZ,[int((lambda v,I:I==(0,1)and v[0]==v[1]==2)(*C.decode_cell(2,a)))for a in range(S['cells'](2))]);assert bdy(2,ch).transpose()*alpha==-2*beta
# Codomain degree2 map (xy,xz,yz)->(beta,beta,0); source columns sum8,12, so f1->-4alpha,f2->-6alpha.
F2=matrix(ZZ,S['cells'](2),3,[beta,beta,vector(ZZ,S['cells'](2))]).transpose() if False else matrix(ZZ,[beta,beta,vector(ZZ,S['cells'](2))]).transpose();F1=matrix(ZZ,[-4*alpha,-6*alpha]).transpose();assert bdy(2,ch).transpose()*F1==F2*R
# Mod2 source has Tor rank2, target Tor1; both F1 reductions vanish for this changed map.
exterior={'relations':['6xy+2xz','4xy+8xz'],'integral_degree2_matrix':[list(r)for r in R],'field_inverse':[list(map(str,r))for r in Qinv],'degree2_Smith':[2,20],'degree3_left_product_row':[int(a)for a in E.row(0)],'degree3_Smith':[2],'square_ideal_augmented_degree3_matrix':[list(r)for r in A],'all_integral_linear_syzygies':[list(r)for r in K],'left_order':'x<y<z; yx=-xy,zx=-xz,zy=-yz; square ideal retained until projection','field_Schreyer':'Degree3 leading-term elimination on augmented ordered generators(f1,f2,x²,y²,z²), exact QQ elimination; displayed integer kernel independently checks all syzygies. Higher degrees not claimed.','derived_mod2':{'source_Tor_degree1_rank':2,'source_H0_degree2_rank':3,'target_Tor_period_map':[0,0],'target_degree2_period_map':[1,1,0],'all_original_F1':[[i,j,int(v)]for(i,j),v in F1.dict().items()],'all_original_F2':[[i,j,int(v)]for(i,j),v in F2.dict().items()]},'hostile':'Rational inverse denominator20/10cannot be integral; delete square generators and degree3kernel loses square-annihilator lifts.'}
# Actual small free 3-polygraph: seven2cells between parallel generating1arrows,
# additionalG has same globular boundary; 3cell compares their vertical pasting.
faces=[{'name':'F'+str(i),'source':'p'+str(i),'target':'p'+str(i+1),'orientation':(-1)**i}for i in range(7)]
# Atom->length2 functor has a literal factorization failure. No conflicting lifts need exist: zero lifts already refutes existence.
path_failure={'source_atom':'e','target_word':['a','b'],'target_factorization':[['a'],['b']],'source_factorizations':[[[],['e']],[['e'],[]]],'compatible_lifts':[]}
# Correct subdivided free path category has exactly one lift of every split; identities included.
paths=[tuple('ab'[i%2]for i in range(n))for n in range(8)];lifts=[{'path':p,'cuts':[{'cut':i,'unique_lift':[p[:i],p[i:]]}for i in range(len(p)+1)]}for p in paths]
poly={'objects':['s','t'],'parallel_1generators':['p'+str(i)for i in range(8)],'2generators':faces+[{'name':'G','source':'p0','target':'p7'}],'3generator':{'name':'Theta','source':['F'+str(i)for i in range(7)],'target':['G']},'signed_boundary7':[(-1)**i for i in range(7)],'globular_source_target_checked':faces[0]['source']=='p0'and faces[-1]['target']=='p7','path_factorization_failure':path_failure,'identity_failure':'SendingG to identity whileG is a nonidentity2generator violates identity reflection.','restricted_success':'Identity functor on this actual free3polygraph has unique identity/composition lifts; separately the subdivided free path category has the literal cuts below. No map to the retained cubical sevenary filler claimed.','all_path_cuts':lifts,'retained_original_obstruction':'Seven signed chains do not supply globular parallel source/target paths or a free-polygraph realization of actual original faces. AddedTheta is a free comparison, not original higher cell.'}
# Two interacting valued frame changes; g,h do not commute and commutator survives.
g=matrix(QQ,[[1,2,0],[0,1,0],[0,0,1]]);h=matrix(QQ,[[1,0,0],[0,1,2],[0,0,1]]);comm=g*h*g.inverse()*h.inverse();assert comm==matrix(QQ,[[1,0,4],[0,1,0],[0,0,1]])
L=matrix.diagonal(QQ,[4,2,1]);frames=[L,g*L,h*g*L];trans=[frames[i+1].inverse()*([g,h][i])*frames[i]for i in range(2)];assert trans[1]*trans[0]==frames[2].inverse()*h*g*frames[0]
indices=[]
for n,m in[(2,1),(3,1),(2,2)]:
 diag=[QQ(2)**n,QQ(2)**m,QQ(2)**(-n-m)];I=[max(QQ(1),a)for a in diag];ia=ZZ(__import__('math').prod(I));ib=ZZ(__import__('math').prod(I[i]/diag[i]for i in range(3)));indices.append({'cocharacter':[n,m,-n-m],'indices':[int(ia),int(ib)]});assert ia==ib==2**(n+m)
building={'g':[list(map(str,r))for r in g],'h':[list(map(str,r))for r in h],'commutator':[list(map(str,r))for r in comm],'frames':[[list(map(str,r))for r in f]for f in frames],'transition_cocycle':[[list(map(str,r))for r in t]for t in trans],'valued_embedding':'Q withv2 embedsQ2; lattices LZ2³,gLZ2³,hgLZ2³ are explicit. No embedding of sourceCfield intoQ2 asserted.','indices':indices,'source_guard':'Complex toric-bundle/building equivalence needsC reductivegroup, not theseQ2 lattices.','relative_orbit_model':'Each newly attached chamber along two adjacent edges has quotient chainZ -> Z with unitboundary; two framed orbits sum two such complexes, with noncommuting transition tracked above.'}
# Changed clique nerve two tetrahedra overlapping triangle012; actual simplicial chain complex.
vertices=range(5);facets=[(0,1,2,3),(0,1,2,4)];cells={d:sorted(set(c for f in facets for c in combinations(f,d+1)))for d in range(4)};bounds={}
for d in range(1,4):
 ix={c:i for i,c in enumerate(cells[d-1])};bounds[d]=matrix(ZZ,len(cells[d-1]),len(cells[d]),{(ix[c[:i]+c[i+1:]],j):(-1)**i for j,c in enumerate(cells[d])for i in range(d+1)})
assert bounds[1]*bounds[2]==0 and bounds[2]*bounds[3]==0
# Stabilizer swaps3,4, fixes0,1,2; augmentation image gcd(1,1,1,2)=Z and actual fixedsection e0.
sec=vector(ZZ,[1,0,0,0,0]);assert sum(sec)==1
nerve={'facets':facets,'cells':cells,'boundaries':{str(d):[list(r)for r in b]for d,b in bounds.items()},'equivariant_stabilizer':'C2 transposition(3,4), acts by signed vertex permutation on every simplex','augmentation_orbit_sizes':[1,1,1,2],'augmentation_image_ideal':1,'minimal_denominator':1,'noncanonical_invariant_section':list(sec),'connecting_prism':'section0-section1=boundary[01]; retained bothsections and stabilizers.','legal_Tietze':'Choose spanning tree01,02,03,04. Each triangle0ij eliminates chordij by its literal oriented boundary. Remaining123,124 relations reduce identity; tetrahedra retain their relation among relations.','source_guard':'Contractible clique complex not sourceBestvina-Bradygroup; no such identification.'}
# Second rationalperiod crosses midpoint independently, exact product-fibre stratification.
strata=[]
for q,r in product([QQ(49)/100,QQ(1)/2,QQ(51)/100],repeat=2):
 choices=lambda t:[0]if t<QQ(1)/2 else[1]if t>QQ(1)/2 else[0,1]
 nq,nr=choices(q),choices(r);full=(len(nq)*len(nr))**9;inv=len(nq)*len(nr);strata.append({'q':str(q),'r':str(r),'full_fibre_count':full,'C3xC3_invariant_count':inv,'invariant_period_pairs':[[9*a,9*b]for a,b in product(nq,nr)],'energy_min':'9*(dist(q,Z)^2+dist(r,Z)^2)'})
module={'parameter_region':'49/100<=q,r<=51/100','invariant_image_ideal_each_component':'9Z','strata':strata,'module':'Z[C3xC3]⊕Z[C3xC3]','rational_section_denominator':9,'noncanonical_integral_section':'evaluate coefficient atidentity in eachcopy; stabilizer trivial, notequivariant','energy_cost':'For sumcoordinatep, constant rationalrepresentative hasnorm²p²/9; integralminimum atp=1 is1, gap8/9.','guard':'This is a separate retainedmodule receiver. Extension of the entire original486coordinate minimizingfibre stillrequires crossedoriginalperiod producers.'}
out={'schema':'Theory388IntegralConstructors-v1','addressed_rectangles':rects,'exterior':exterior,'polygraph':poly,'valued_building':building,'clique_nerve':nerve,'stabilizer_two_parameter':module,'automatic_promotions':0}
(D/'integral-constructors-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('rectangles',len(rects[0]['nonempty_full_addressed_filling']),len(rects[1]['nonempty_full_addressed_filling']),'exteriorSmith2,20; allchecks')
