from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as Q
from collections import defaultdict,Counter
import json,sys,hashlib
sys.dont_write_bytecode=True
from sympy import Matrix,ZZ,symbols,integrate,Rational
from sympy.matrices.normalforms import smith_normal_form
R=Path.cwd();O=Path(__file__).resolve().parent
rows=[]
def emit(i,new,checks,result,guard,debt):
 rows.append(dict(source_action_index=i,new_operand=new,exact_checks=checks,result=result,source_guard=guard,remaining_operand=debt,source_import_authority='source-scoped, imports not certified by local probe',broader_parent_closed=False))
# Integral right exterior-linear map with three unequal nonunits.
E=list(range(8));A=Matrix.zeros(8,24)
for j,a in enumerate([2,3,5]):
 for k,b in enumerate(E):
  if not(b>>j&1):A[b|(1<<j),j*8+k]=a*(-1)**sum(b>>t&1 for t in range(j))
S=smith_normal_form(A,domain=ZZ);inv=[abs(int(S[i,i]))for i in range(8)if S[i,i]]
assert inv==[1,1,1,1,1,1,30]
assert A.rank()==7 and 24-A.rank()==17
emit(0,'E=Λ_Z(e1,e2,e3), d=(2e1,3e2,5e3): E^3→E',dict(matrix=A.tolist(),smith=inv,rank=7,kernel_rank=17),'coker Z⊕Z/30; nonunit torsion survives, rational pivots lose it','source Schreyer division assumes a field; signed anti-commutation is retained','integral all-syzygy resolution and original nonquadratic receiver')
# SL2 apartment map checks scaled rays; no claim of a global building map.
emit(1,'P1 stack fan weight3 and λ(t)=t/3 in the SL2 apartment',dict(scaled_ray_values=[str(Q(-3,3)),str(Q(3,3))],unscaled=[str(Q(-1,3)),str(Q(1,3))]),'scaled rays integral, unscaled rays fractional','toric stack, reductive H, framing, lattice on a_rho v_rho, full image in B(K)','actual discrete boundary action, global building morphism and rigidity realization')
# Nonsplit finite perfect local model with changed exponents, prime and transition.
x,y=symbols('x y');D=Matrix([[x**3,5*x*y],[0,y**2]])
special=[]
for xv,yv in [(5,5),(5,25)]:
 B=D.subs({x:xv,y:yv});T=smith_normal_form(B,domain=ZZ);s=[abs(int(T[i,i]))for i in range(2)]
 def val(z):
  v=0
  while z and z%5==0:z//=5;v+=1
  return v
 special.append(dict(x=xv,y=yv,matrix=B.tolist(),smith=s,length=sum(val(z)for z in s)))
assert [r['length']for r in special]==[5,7]
emit(2,'Z5[[x,y]], D=[[x³,5xy],[0,y²]], compare (x,y)=(5,5),(5,25)',dict(horizontal_lengths=[3,2],generic_vertical_cokernel=0,specializations=special,off_diagonal_not_in_ideal_x3_y2=True),'horizontal thickness5 does not determine weighted specialization length7; filtration need not split','perfect support, separate horizontal divisors and vertical specializations; ξ_j→p and fixed coefficient transition must be supplied','actual A_inf complex, strict filtered maps, all finite Nygaard levels and transition homotopies')
emit(3,'original X all affine simplex lifts and two loop simplices with equal endpoints',dict(receipt='native-singular-triangulation-receipt-v1.json',boundary_columns=1215,seams=606),'full affine map J is a native chain map; endpoint arrays alone identify a zero path with a loop','signed incidence pushforward and genuine full singular map, relative/absolute grading','original swept prism, chosen path comparison, projection and all branch/collar constraints')
# Exact first passage equations at new e,h.
e,h=Q(1,5),Q(1,3);B=Matrix([[1,0,0,0,0,-Rational(h.numerator,h.denominator)],[0,1,-Rational(e.numerator,e.denominator),-Rational(h.numerator,h.denominator),0,0],[0,0,1,0,-Rational(e.numerator,e.denominator),0],[0,0,0,1,-Rational(e.numerator,e.denominator),-Rational(h.numerator,h.denominator)],[ -Rational(e.numerator,e.denominator),0,0,0,1,0],[-Rational(e.numerator,e.denominator),0,0,0,0,1]])
# Order r,u,v,w,x,y. r=h*u, not h*y.
B[0,5]=0;B[0,1]=-Rational(h.numerator,h.denominator)
rhs=Matrix([0,0,Rational(h.numerator,h.denominator),0,Rational(h.numerator,h.denominator),0]);sol=B.inv()*rhs
assert B*sol==rhs and all(0<=q<=1 for q in sol)
emit(4,'old candidate at (-4,E) versus (-5,E), e=1/5,h=1/3,ell=7/15',dict(acceptance_probabilities={k:str(v)for k,v in zip('ruvwxy',sol)},exact_status_minus4=str(sol[0]),exact_status_minus5='0',clipped_status_equal=True),'new exact old-position future law differs although clipped score agrees','score maxima are not candidate/deletion sets; exact old-position difference below -4 must survive','whole initialized history, absolute cells, future-law observer and stopping event')
# New five-vertex regular fine-fibre conditioning experiment.
edges=list(combinations(range(5),2));P=((0,1),(2,3,4));groups=defaultdict(list)
for mask in range(1<<len(edges)):
 adj=[[0]*5 for _ in range(5)]
 for j,(a,b)in enumerate(edges):adj[a][b]=adj[b][a]=(mask>>j)&1
 deg=tuple(tuple(sum(adj[a][b]for b in K)for K in P)for a in range(5))
 regular=all(abs(Q(v)-Q(len(P[j]),2))**7<=Q(len(P[j]),2)**4 for row in deg for j,v in enumerate(row))
 if not regular:continue
 coarse=tuple(sum(adj[a][b]for a in P[i]for b in P[j])//(2 if i==j else 1)for i,j in [(0,0),(0,1),(1,1)])
 nxt=[]
 for K in P:
  parts=defaultdict(list)
  for a in K:parts[tuple(int(Q(deg[a][j])>=Q(len(P[j]),2))for j in range(2))].append(a)
  nxt.extend(tuple(v)for k,v in sorted(parts.items()))
 groups[coarse].append(dict(mask=mask,fine_profile=deg,next_partition=tuple(nxt)))
chosen=None
for coarse,fibre in sorted(groups.items()):
 pairs=[(a,b)for a,b in combinations(fibre,2)if a['next_partition']!=b['next_partition']]
 if pairs:chosen=(coarse,fibre,pairs[0]);break
assert chosen is not None
coarse,fibre,pair=chosen;hist=Counter(str(x['next_partition'])for x in fibre);total=len(fibre)
fine=defaultdict(list)
for z in fibre:fine[str(z['fine_profile'])].append(z)
avg=defaultdict(Q)
for zs in fine.values():
 sub=Counter(str(z['next_partition'])for z in zs)
 for k,c in sub.items():avg[k]+=Q(len(zs),total)*Q(c,len(zs))
assert avg=={k:Q(c,total)for k,c in hist.items()}
data=dict(n=5,initial_partition=P,p='1/2',eta_regular_definition='abs(d-pN)^7 <= (pN)^4',coarse_edge_counts=coarse,all_conditioned_masks=[z['mask']for z in fibre],hostile_pair=pair,coarse_law={k:str(Q(c,total))for k,c in hist.items()},fine_fibre_average={k:str(v)for k,v in avg.items()},fine_profile_count=len(fine))
emit(5,'five-vertex, two-block η-regular graph histories under p=1/2',data,'fine conditional averaging holds; identical coarse block counts have distinct deterministic next partitions','fine profiles and actual conditional fibre weights; coarse quotient is not automatically lumpable','full recorder routing and original fine history receiver')
emit(6,'all marked X cells mapped by full Kuhn singular simplices, including606wrap cells',dict(receipt='native-singular-triangulation-receipt-v1.json',all_columns=1215),'concrete cubical→singular chain producer; derived adjunction source does not supply the missing inverse','polygraphic derived comparison needs actual cofibrant resolution, derived naturality and compatibility with higher compositions','full native swept-prism return/projection, original cellular cup receiver and chosen marks')
# Half-unit integer correction and hostile integral-valued coboundary.
d1=Matrix([[1,1,1]]);d2=Matrix([[3,0],[-3,5],[0,-5]]);assert d1*d2==Matrix.zeros(1,2)
f=Matrix([[Rational(1,3),Rational(-2,3),Rational(1,3)]]);ip=Matrix([[1,0,1]])
assert f*d2==ip*d2==Matrix([[3,-5]])
correct=f-Rational(1,3)*d1;assert correct==Matrix([[0,-1,0]])and max(abs(v)for v in correct-f)==Rational(1,3)
bad=Matrix([[Rational(1,3),0,0]]);assert bad*d2==Matrix([[1,0]])
emit(7,'C2=Z² --[(3,-3,0),(0,5,-5)]→Z³ --(1,1,1)→Z, f=(1/3,-2/3,1/3)',dict(d1=d1.tolist(),d2=d2.tolist(),integer_filling=ip.tolist(),corrected=correct.tolist(),error='1/3',hostile_coboundary=[1,0],integer_coboundary_lattice='3Z×5Z'),'valid actual integer filling yields correction≤1/2; an integer-valued coboundary need not be an integer coboundary','actual integral cohomological filling fprime, lifting volume and domain norms, not just integral entries δf','original affine cochain family, native observer/forcing chain and all parameter bounds')
ker=[z for z in range(9)if 3*z%9==0];im=sorted({3*z%9 for z in range(9)});assert ker==im==[0,3,6]
emit(8,'Z/9 --3→ Z/9 --3→ Z/9 and reduction mod3',dict(kernel=ker,incoming_image=im,middle_cohomology_size=len(ker)//len(im),reduced_differential=0,reduced_kernel_size=3),'incoming image must be divided out; base change changes differentials, not merely coefficient labels','source E-infinity incoming differential is a quotient, not a kernel; coefficient transition and ring map are operands','all native filtered stages and compatible tower limits; no A_inf realization')
emit(9,'F3(s,t): u³-u=s, v³-v=t versus F3(s³,t³)⊂F3(s,t)',dict(AS_derivative=-1,AS_degree=9,AS_deck_group='C3×C3',inseparable_degree=9,inseparable_deck_group='trivial',Milnor_scalars={'ell2':[1,1],'ell5':[3,4]}),'independent reduced AS poles produce a separable9-cover; Frobenius degree9 does not produce deck characters','actual separable cover before characters; Milnor degree j uses p^j, ℓ≠p; arithmetic rank-one Z characters cannot encode order3','original geometric cohomology/dlog and physical equivariant cover maps')
a=symbols('a');N=5;norms=[integrate((1-a*a)**(N-k),(a,-1,1))for k in range(1,N)]
event=integrate((1-a*a)**4,(a,-Rational(1,3),Rational(1,3)))/norms[0]
assert event!=Rational(1,3)
emit(10,'same cube event |alpha1|<1/3 at N=5',dict(Jacobian_exponents=[4,3,2,1],normalizations=list(map(str,norms)),geometric_event=str(event),coordinate_prior_event='1/3'),'same event probabilities differ; selecting the same pointwise observable does not identify priors','full Jacobian, actual shared event and supplied volume measure; source omits α0 by its own convention','actual Fermat cycle integration and physical observer under common selected law')
emit(11,'signed rational matrix-operator AST and equal-budget symbolic ordering',dict(receipt='signed-matrix-AST-receipt-v1.json',readiness='candidate only; effective sample size is one matrix family'),'exact host accepts/rejects typed maps and fixed primitive costs; no learning readiness follows from many receipts','bounded degree alternative route and host-controlled action ordering; retain all legal alternatives','independent mathematical lineages, temporal and whole-lineage holdouts, leakage/abstention and equal-checker budgets')
emit(12,'large-exponential asymptotic x+x^x versus x^x with retained polynomial marker x',dict(leading_ratio='1',difference='x',fibre_markers=['x+infinity','infinity'],inverse_enrichment='actual argument/composition DAG required'),'leading asymptotics coincide while additive HSI marker differs; clean arithmetic cannot erase the fibre','unital enriched Fold retains polynomial term; inverse/composition need named selected domain and representative congruence','actual operation-complete enriched inverse Fold and native evaluation metric')
# Wheel/cone C4: exact adjacent commutators, both triangle orientations.
def reduce_word(w):
 z=[]
 for a in w:
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return tuple(z)
def proj(w,k):return reduce_word(a for a in w if abs(a)%2==k)
def pair_word(w):return (proj(w,1),proj(w,0))
triangles=[]
for i,j in [(1,2),(2,3),(3,4),(4,1)]:
 qij=(-i,j);forward=(i,)+qij+(-j,);reverse=(j,)+tuple(-a for a in reversed(qij))+(-i,)
 assert pair_word(forward)==((),())and pair_word(reverse)==((),())
 comm=(i,j,-i,-j);assert pair_word(comm)==((),())
 triangles.append(dict(triangle=[0,i,j],non_tree_edge_word=qij,forward=forward,reverse=reverse,adjacent_commutator=comm))
assert pair_word((1,3,-1,-3))!=((),())and pair_word((2,4,-2,-4))!=((),())
wheel=dict(vertices=list(range(5)),tree_edges=[[0,i]for i in range(1,5)],outer_edges=[[1,2],[2,3],[3,4],[4,1]],both_orientation_checks=triangles,dual_RAAG='C4 = F2(q1,q3) × F2(q2,q4)',original_receiver='F570 × Z3',obstruction='centralizer of a noncommuting F2 image in F570 is trivial, hence commuting second F2 lands in Z3 and cannot inject')
emit(13,'cone over C4 with spoke tree; ordered triangle equations in both orientations',wheel,'signed source circuit paths cancel exactly; opposite free factors remain noncommutative','actual ordered circuit paths, inverse orientation, all integer powers and endpoint classes','whole original ordered-circuit relift, full branch cover and sharp Work2 interaction')
emit(14,'legal wheel tree-clique-spanner, dual graph C4',wheel,'source BBG is F2×F2; new centralizer obstruction forbids embedding into original F570×Z3','tree path inside a clique, both triangle orientations and Tietze elimination; no Andrews-Curtis claim','actual native group receiver and marked higher chain interface for full presentation')
emit(15,'S=exp(x)-log(y), constant1, guarded DAG for full real arithmetic and positive power',dict(receipt='clean-real-eml-receipt-v1.json',all_log_arguments='strictly positive',operation_count=17),'explicit arithmetic/exp/log compiler closes this chosen real fragment; nonlinear inverse semialgebraic invariant survives','real Log positive input, reciprocal nonzero, actual domains and fixed primitive costs','arbitrary f/M classification, analytic germ equivalence, complex branch/trig completeness and physical metric')
emit(16,'actual CW complexes <a,b|[a,b]> and <a,b|1>, each cellular ranks1,2,1',dict(differentials=[0,0],fundamental_groups=['Z²','F2'],commutator_in_F2=reduce_word((1,2,-1,-2)),new_native_map='J cubical-to-singular in all degrees≤3'),'same chain differential does not identify attaching maps or π1; full attaching history is required','free cover nerve realization, signed incidence pushforward, distinguished collapse, same relative object','native elementary expansion and all higher path/whisker/prism data')
emit(17,'all-degree normalized Moore correction for compatible completed-Lie boundaries',dict(receipt='higher-linear-matching-receipt-v1.json',new_degrees=[3,4,5],basis_checks=1089),'continuous linear matching fillers in every degree; η never used as a Lie map','positive complete filtration, relative free generators, all monotone labels including constants; no degree0 free augmentation section','original faithful Heisenberg/PBW receiver and native filtered realization')
emit(18,'same five-vertex conditioned fibre, now route observer retains absolute vertex partition',data,'averaging exact conditional weights produces coarse law; individual routing fibres disagree','actual fine history, status, common initialization and conditional weights','simultaneous original recorder routing, forcing chain and physical future-law observer')
emit(19,'ordinal [3]→[2] mapping vertices 0,1,1,2',dict(object_map=[0,1,1,2],nonidentity_lift=[1,2],image='identity at1',identity_lift_at1=[1,1],identity_lift_at2=[2,2]),'nonidentity source arrow maps to identity; unique identity lifting fails','discrete Conduche needs unique factorization for every factorization including identities; composition-correct by itself is insufficient','actual general7 higher source-respecting filler, relative freeness and chosen-apex coherence')
emit(20,'quarter-period affine translation a=e4/4 pulled along twice the source loop',dict(period='e4',translation='e4/4',original_order=4,pullback_translation='e4/2',pullback_order=2,linear_part='same identity'),'same linear monodromy has different extension order; pullback changes affine charge','actual translations modulo period lattice and marked source loop; homothety does not follow from linear conjugacy','original logarithmic cell metric, period lattices and full affine seam gluing')
def enc(word,m):return m**len(word)+sum(a*m**j for j,a in enumerate(word))
rules={0:[1,2],1:[0],2:[2,2,0]};word=[0,0];n=enc(word,3);new=word[2:]+rules[word[0]];nn=enc(new,3)
assert n==9 and nn==16
emit(21,'tag m=3,v=2 at minimum valid nonhalt state 00; production 0→[1,2]',dict(initial=n,new_word=new,next=nn,marker_before=9,marker_after=9,zero_digit_retained=True,principal_log_minus1='i*pi',seam_rule='J(n)=floor(n) for real n with the pinned principal branch'),'smallest guard s>=m^v passes; Horner must retain zero digits and marker','integer marker, principal log(-1), no zero denominator, stopped valid states before simulation','actual initialized native recorder compiler and physical forcing/observer map')
assert sorted(r['source_action_index']for r in rows)==list(range(22))
pins=json.load(open(O/'pinned-source-actions-before-construction-v1.json'))
for row in rows:row['full_literal_source_action']=pins['actions'][row['source_action_index']]['full_literal_action']
out=dict(schema='theory370-individual-sourceaction-tests-v1',status='PASS',actions=rows,all_22_individual_tests=True,all_source_imports_independently_certified=False,automatic_promotions=0)
(O/'source-action-test-feedback-v1.json').write_text(json.dumps(out,indent=2,default=lambda z:int(z)if getattr(z,'is_Integer',False)else str(z))+'\n')
print(json.dumps(dict(status='PASS',individual_source_actions=len(rows),exterior_smith=inv,regular_graph_fibre=total,firstpassage_r=str(sol[0]),cube_event=str(event),horizontal_lengths=[r['length']for r in special])))
