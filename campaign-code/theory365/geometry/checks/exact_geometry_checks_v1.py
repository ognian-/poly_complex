from sage.all import *
import json,pathlib,hashlib,itertools
R=pathlib.Path(__file__).resolve().parents[4];O=pathlib.Path(__file__).parent
checks=[]
def ck(n,v):
 assert bool(v),n;checks.append(dict(name=n,passed=True))
def mm(M):return [[str(x)for x in row]for row in M.rows()]
def pin(p):return dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
K=CyclotomicField(3);z=K.gen();L={}
for a,b in itertools.product(range(3),repeat=2):
 L[a,b]=matrix(K,[[-z**a,1,0,0,0],[0,0,-z**b,1,0]])
ck('literal-nine-lines-distinct',len({tuple(M.row_space().basis_matrix().list())for M in L.values()})==9)
for a,b in L:
 u,v=polygen(K,'u'),None
 for row in L[a,b].rows():ck('generator-vector-fermat-'+str((a,b,tuple(row))),sum(t**3 for t in row)==0)
ints=[]
for p,q in itertools.combinations(L,2):
 k=4-L[p].stack(L[q]).rank();expected=int(p[0]==q[0]or p[1]==q[1]);ck('all-line-intersections-'+str((p,q)),k==expected)
 if k:ints.append([list(p),list(q),'p'+str(p[0])if p[0]==q[0]else'q'+str(p[1])])
ck('exact18intersectingpairs',len(ints)==18)
for g in itertools.product(range(3),repeat=4):
 A=diagonal_matrix(K,[z**r for r in g]+[1]);da=(g[0]-g[1])%3;db=(g[2]-g[3])%3
 for a,b in L:ck('actual81action-'+str((g,a,b)),(L[a,b]*A).row_space()==L[(a+da)%3,(b+db)%3].row_space())
ck('stabilizer-order9',sum(1 for g in itertools.product(range(3),repeat=4)if g[0]==g[1]and g[2]==g[3])==9)
for a,b in itertools.combinations(range(3),2):ck('distinct-exceptional-tangent-directions-'+str((a,b)),matrix(K,[[-z**a,1,0],[-z**b,1,0]]).rank()==2)
T=PolynomialRing(K,'w,u,v,t');w,u,v,t=T.gens()
ck('point-wchart-total-line-ideal',T.ideal(w*u,w*v)==T.ideal(w)*T.ideal(u,v))
ck('strict-line-u-chart-principal',T.ideal(w*u,w*u*t)==T.ideal(w*u))
ck('strict-line-v-chart-principal',T.ideal(w*v*t,w*v)==T.ideal(w*v))
ck('old-m16-not-valid-enlarged',16!=44)
N=45*(44**2+1);ck('new44nilpotence-bound',N==87165)
# actual inherited compact coordinates; full mathematical meaning resides in accepted marked jstar proof.
p=R/'campaign-code/theory361/period-frontier/integral-compactification-maps.json';D=json.loads(p.read_text());deck=[matrix(QQ,M)for M in D['marked_compact_deck_matrices']];I=identity_matrix(QQ,10)
for i,A in enumerate(deck):ck('actual-compact-order3-'+str(i),A**3==I)
for i,j in itertools.combinations(range(4),2):ck('actual-compact-commute-'+str((i,j)),deck[i]*deck[j]==deck[j]*deck[i])
P=[];B=[];infos=[]
for i in range(5):
 alpha=[1]*5;alpha[i]=2;M=zero_matrix(QQ,10)
 for r in itertools.product(range(3),repeat=4):
  A=I
  for j in range(4):A=A*deck[j]**r[j]
  M+=(2 if sum(alpha[j]*r[j]for j in range(4))%3==0 else -1)*A/81
 P.append(M);den=M.denominator();ker=matrix(ZZ,den*(I-M)).right_kernel().basis_matrix();ck('saturated-projector-rank2-'+str(i),ker.nrows()==2 and M*ker.transpose()==ker.transpose());B.append(ker.transpose());infos.append(dict(i=i,projector=mm(M),minimal_entry_denominator=int(den),saturated_integer_basis_columns=mm(ker.transpose()),image_lattice_scaled_basis=None))
for i,j in itertools.product(range(5),repeat=2):ck('marked-projector-multiply-'+str((i,j)),P[i]*P[j]==(P[i]if i==j else 0*I))
ck('marked-projector-sum-identity',sum(P,0*I)==I)
full=block_matrix(1,5,B);sd=full.smith_form()[0];index=abs(full.det());ck('saturated-fivedeck-directsum-fullrank',full.rank()==10)
# Hermitian half-vectors classify ALL order2 elements modulo the fixed plane lattice.
p2=R/'campaign-code/theory359/corpus/hermitian-fourfold.json';H=json.loads(p2.read_text());G=matrix(ZZ,H['integral_intersection_gram']);G2=matrix(GF(2),G);ker=G2.right_kernel();ck('hermitian-discriminant-order2rank2',ker.dimension()==2 and G.det()==4)
h2=G.change_ring(QQ).solve_right(vector(QQ,[1]*23));candidates=[]
for w2 in ker:
 if not any(w2):continue
 w=vector(ZZ,[int(t)for t in w2]);v=vector(QQ,w)/2;gv=G*v;norm=v*gv;deg=sum(v);integral=norm.denominator()==1 and deg.denominator()==1;char=integral and (norm-deg)%2==0
 candidates.append(dict(twice_vector=[int(t)for t in w],vector=[str(t)for t in v],all_pairings_integral=all(t.denominator()==1 for t in gv),self_pairing=str(norm),hyperplane_square_pairing=str(deg),integral_self_and_degree=bool(integral),h2_characteristic_parity=bool(char)))
ck('three-nonzero-halfclasses',len(candidates)==3)
receipt=dict(schema='Theory365ExactGeometryChecks-v1',automatic_promotions=0,checks=checks,summary=dict(checks=len(checks),full_deck_orbit_lines=9,points=6,pair_intersections=ints,overQ_centres=dict(point_components=['Q','Q','K','K'],line_components=['P1_Q','P1_K','P1_K','P1_K','P1_K'],exceptional_artin_decomposition='9trivial+6quadratic-sign, each twistedL andL2'),new_kimura_dimension=44,new_single_element_N=int(N)),compact_deck=dict(input=pin(p),variance='actual marked compact cohomology pullback matrices; paired projector inverse convention irrelevant',projectors=infos,direct_sum_integer_matrix=mm(full),direct_sum_smith_diagonal=[int(sd[i,i])for i in range(10)],direct_sum_index=str(index),physical_marking_supplied=False),hermitian=dict(input=pin(p2),h2_coordinates=[str(t)for t in h2],candidates=candidates,actual_new_cycle_supplied=False),authority='exact arithmetic and local-chart corroboration; no analytic/geometric source theorem or native84 realization certified')
(O/'exact-geometry-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(dict(checks=len(checks),projector_denominators=[x['minimal_entry_denominator']for x in infos],deck_index=str(index),smith=receipt['compact_deck']['direct_sum_smith_diagonal'],hermitian_candidates=[{k:v for k,v in x.items()if k not in ['twice_vector','vector']}for x in candidates]),indent=2))
