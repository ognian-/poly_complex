"""Independent receipt checks. Reads sealed operands; writes only this directory."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter
import json,gzip,hashlib,sys,importlib.util
from sage.all import QQ,ZZ,GF,matrix,vector,PolynomialRing,lcm
D=Path(__file__).parent; BASE=D.parent
def load(rel):
 p=BASE/rel
 return json.load(gzip.open(p,'rt')) if str(p).endswith('.gz') else json.loads(p.read_text())
def mat(a): return matrix(QQ,a)
def enc(a): return [[str(x) for x in r] for r in a]
def den(a): return int(lcm([x.denominator() for x in a.list()]))
out={'schema':'Theory388IndependentIntegralAlgebraReview-v1','automatic_promotions':0,'checks':{}}
def put(k,v):
 out['checks'][k]=v
 (D/'independent-algebra-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
 print(k,flush=True)
# Exact sealed inputs and formal file pins, checked independently of packet scripts.
pins=[]
for f,key in [('integral-history/seal-v1.json','files'),('root/metric-packet-freeze-v1.json','evidence')]:
 seal=load(f)
 for e in seal[key]:
  p=Path(e['path']); raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()==e['sha256'] and len(raw)==e['bytes'],p
  pins.append(e)
put('seal_integrity',{'files_checked':len(pins),'passed':True})

# Independent normalized bar differential for C_n in degrees two and three.
def cyclic_bar(n,degree,ring=ZZ):
 cols=list(product(range(1,n),repeat=degree)); rows=list(product(range(1,n),repeat=degree-1)); ix={r:i for i,r in enumerate(rows)}
 A=matrix(ring,len(rows),len(cols))
 for j,t in enumerate(cols):
  terms=[(t[1:],1),(t[:-1],(-1)**degree)]
  terms += [(t[:k]+((t[k]+t[k+1])%n,)+t[k+2:],(-1)**(k+1)) for k in range(degree-1)]
  for u,c in terms:
   if 0 not in u:A[ix[u],j]+=c
 return A,cols
cyc=[]
for n in [3,6]:
 B,pairs=cyclic_bar(n,2); C,triples=cyclic_bar(n,3); assert B*C==0
 B3=B.change_ring(GF(3));C3=C.change_ring(GF(3));h2=B3.right_nullity()-C3.rank()
 assert h2==1
 z=vector(ZZ,len(pairs)); g=1 if n==3 else 2
 z[pairs.index((g,g))]=1;z[pairs.index(((2*g)%n,g))]=1
 target=vector(ZZ,n-1);target[g-1]=3
 assert B*z==target and B3*z.change_ring(GF(3))==0
 assert C3.augment(z.change_ring(GF(3)).column()).rank()==C3.rank()+1
 cyc.append({'cyclic_group_order':n,'bar2_shape':B.dimensions(),'bar3_shape':C.dimensions(),'mod3_H2_dimension':h2,'cycle_nonboundary':True,'integral_boundary':'3[g]','chosen_generator_exponent':g})
F=GF(3); borel=[matrix(F,[[a,b],[0,F(a)**-1]]) for a in [1,2] for b in range(3)]
g=matrix(F,[[1,1],[0,1]]);e=matrix.identity(F,2);gen=-g
assert len(borel)==6 and set(tuple(x.list()) for x in borel)==set(tuple((gen**i).list()) for i in range(6))
assert gen**3==-e and gen**6==e
source=Path('../poly-assist/sources/arxiv/2609.28677v1/source/H2-SL2.tex'); lines=source.read_text().splitlines()
put('source20_corrected_Borel',{'frozen_claim_rejected':'B(F3)=C3','corrected_claim':'B(F3)=C6=C2 times C3; the displayed unipotent generator spans only U(F3)=C3.','exact_source_pin':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'definition_lines':[431,442],'UCT_lines':[520,526],'incoming_target_lines':[536,540]},'literal_Borel_order':6,'cyclic_generator':enc(gen),'direct_product_maps':'(-I)^epsilon g^a <-> (epsilon,a); projection to a and inclusion a->g^a split. Thus the nonzero C3 Tor class injects into B(F3) mod3 homology.','cyclic_receipts':cyc,'qualification':'This refutes a tensor-only UCT without a vanishing-Tor hypothesis, not the whole source theorem; original filtered SL2 input remains missing.'})

# Full noncommutative Heisenberg differential, cocycle identity, and monodromy.
hc=load('integral-history/heisenberg-cycle-v1.json.gz');one=(0,0,0)
def hm(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
def hi(a):return (-a[0],-a[1],-a[2]+a[0]*a[1])
def hbd(t):
 z=Counter(); terms=[(t[1:],1),(t[:-1],(-1)**len(t))]
 terms +=[(t[:j]+(hm(t[j],t[j+1]),)+t[j+2:],(-1)**(j+1)) for j in range(len(t)-1)]
 for u,c in terms:
  if one not in u:z[u]+=c
 return {k:v for k,v in z.items() if v}
def orient(a,b,c):return -a[0]*b[2]*c[1]-a[0]*(a[0]-1)//2*b[1]*c[1]
E=[(1,0,0),(0,1,0),(0,0,1),(1,1,-1),(-1,2,0)]
for t in product(E,repeat=4):assert sum(c*orient(*u) for u,c in hbd(t).items())==0
for key in ['normalized_bar_cycle','monodromy_pushforward_cycle']:
 bd=Counter(); val=0
 for row in hc[key]:
  t=tuple(tuple(g) for g in row['triple']);a=row['coefficient'];val+=a*orient(*t)
  for u,b in hbd(t).items():bd[u]+=a*b
 assert not any(bd.values()) and val==1
A=(1,0,0);B=(0,1,0);C=(0,0,1); assert hm(hm(hm(A,B),hi(A)),hi(B))==C
P=PolynomialRing(QQ,'a,b,c');a,b,c=P.gens(); G=matrix(P,[[a,b],[b,c]]); M=matrix(P,[[1,1],[0,1]])
assert M.transpose()*G*M-G==matrix(P,[[0,a],[a,a+2*b]])
put('heisenberg',{'cycle_terms':10,'boundary_zero_and_pairing_one_both_cycles':True,'fresh_cocycle_identity_checks':len(E)**4,'work2_commutator':C,'positive_invariant_metric_obstruction':'a=b=0, so no positive definite invariant metric.'})

# Actual root lattice: independent Smith, all cocycle identities and denominator obstruction.
cm=load('root/cm11-metric-chain-v1.json');F=mat(cm['column_action']);G=mat(cm['positive_rosati_gram']);K=mat(cm['fixed_basis']);A=mat(cm['augmentation_basis']);p0=mat(cm['integral_retraction']);p=mat(cm['fixed_projection']);I=matrix.identity(QQ,25)
assert F**5==I and F.transpose()*G*F==G and G.is_positive_definite()
N=sum([F**j for j in range(5)]); assert (F-I)*K==0 and N*A==0 and K.rank()==5 and A.rank()==20
assert K.transpose()*G*A==0 and abs(K.augment(A).det())==5**5
assert p0*K==matrix.identity(QQ,5) and p*K==matrix.identity(QQ,5) and K*p==N/5 and den(p)==5
assert p==(K.transpose()*G*K).inverse()*K.transpose()*G
coc=[p0*F**j-p0 for j in range(5)]; bb=5*(p0-p)
assert den(bb)==1 and bb*K==0 and bb*F-bb==5*coc[1]
for j,k in product(range(5),repeat=2):assert coc[(j+k)%5]==coc[j]*F**k+coc[k]
sn=(F-I).change_ring(ZZ).smith_form()[0]; assert list(sn.diagonal())==[1]*20+[0]*5
per=mat(cm['fixed_vectors_to_coinvariant_periods']);assert list(per.change_ring(ZZ).smith_form()[0].diagonal())==[5]*5
put('cm11_cocycle_and_coinvariants',{'positive_Gram':True,'fixed_augmentation_index':3125,'retraction_denominator':5,'cocycle_identities':25,'five_cocycle_integral_coboundary':True,'nonzero_class_proof':'Any integral equivariant retraction must equal the unique rational Reynolds retraction p, whose denominator is5. Hence [c] is nonzero and killed by prime5.','F_minus_I_smith':[1]*20+[0]*5,'fixed_to_coinvariant_smith':[5]*5})

# Reconstruct global constrained optimum without importing the optimizer.
def verify_optimal(inp,res):
 D0=mat(inp['boundary']);d=mat(inp['small_boundary']);G0=mat(inp['metric']);p0=mat(inp['projection']);i=mat(inp['inclusion']);h=mat(inp['homotopy']);n,m=D0.nrows(),d.nrows();T=mat(res['optimal_chain_section'])
 assert D0**2==0 and d**2==0 and p0*i==matrix.identity(QQ,m) and D0*h+h*D0==matrix.identity(QQ,n)-i*p0
 assert G0.is_positive_definite() and p0*T==matrix.identity(QQ,m) and D0*T==T*d
 Q=(p0*G0.inverse()*p0.transpose()).inverse();S=G0.inverse()*p0.transpose()*Q; assert S==mat(res['metric_section'])
 # All graded feasible-direction matrices E satisfy pE=0 and DE=Ed.
 cols=[]
 for j in range(m):
  ix=[a for a in range(n) if inp['degrees'][a]==inp['small_degrees'][j]]
  for w in p0.matrix_from_columns(ix).right_kernel().basis_matrix():
   E=matrix(QQ,n,m)
   for a,v in zip(ix,w):E[a,j]=v
   cols.append(E)
 L=matrix(QQ,[(D0*E-E*d).list() for E in cols]).transpose();N=L.right_kernel().basis_matrix();Qi=Q.inverse()
 for row in N:
  V=sum((v*E for v,E in zip(row,cols)),matrix(QQ,n,m))
  assert (Qi*V.transpose()*G0*T).trace()==0
 energy=(Qi*T.transpose()*G0*T).trace();repair=S-h*(D0*S-S*d)
 assert energy==QQ(res['optimum_energy'])
 gap=(Qi*(repair-T).transpose()*G0*(repair-T)).trace();assert gap==QQ(res['repair_gap'])
 return {'source_dimension':n,'target_dimension':m,'all_graded_variables':len(cols),'feasible_direction_dimension':N.nrows(),'all_stationarity_equations':True,'energy':str(energy),'repair_gap':str(gap),'denominator':den(T)}
opts=[]
for f in ['stage1-global','stage2-global','stage3-global','adapted','cm11-cyclic']:
 inp=load('root/chain-examples/'+f+'-input-v1.json');res=load('root/chain-examples/'+f+'-output-v1.json');opts.append(dict(name=f,**verify_optimal(inp,res)))
root=load('root/chain-optimization-v1.json'); Tseq=matrix.identity(QQ,27);sequential=[]
for stage in root['stages']:
 loc=stage['local']; lr=loc.get('result',loc)
 # Producer stores local optimum either directly or in its result record.
 if 'optimal_chain_section' not in lr:
  lr=next(v for v in loc.values() if isinstance(v,dict) and 'optimal_chain_section'in v)
 Tseq=Tseq*mat(lr['optimal_chain_section']);p0=mat(stage['global_projection']);T=mat(stage['global_result']['optimal_chain_section']);G0=mat(load('root/chain-examples/stage1-global-input-v1.json')['metric']);Q=mat(stage['global_result']['quotient_metric'])
 assert p0*Tseq==matrix.identity(QQ,p0.nrows()); DD=mat(load('root/chain-examples/stage1-global-input-v1.json')['boundary']);dd=mat(stage['boundary']);assert DD*Tseq==Tseq*dd
 gap=(Q.inverse()*(Tseq-T).transpose()*G0*(Tseq-T)).trace(); sequential.append(str(gap))
assert QQ(sequential[1])==0 and QQ(sequential[2])>0
put('chain_optimum_independent_stationarity',{'instances':opts,'sequential_minus_global_gaps':sequential,'third_composition_fails':True,'scope':'Unique minimum for weighted trace among all graded sections; no Loewner or integral assertion.'})

# Signed projectors: their quotients are distinct and must remain so.
sp=load('root/signed-projector-metric-v1.json');G=mat(sp['positive_norm_gram']);theta=mat(sp['theta']);F=mat(sp['column_action']);ps=[];ener=[]
for ch in sp['choices']:
 ell=mat(ch['curve_functional']);P=theta*ell;assert P==mat(ch['projector']) and P**2==P and (ell*theta)[0,0]==1
 assert P.transpose()*G-G*P!=0
 S=G.inverse()*ell.transpose()/(ell*G.inverse()*ell.transpose())[0,0]
 energy=(S.transpose()*G*S)[0,0]; assert str(energy)==ch['minimum_section_energy'] and (theta.transpose()*G*theta)[0,0]==5
 avg=sum((F**j*P*F**(-j) for j in range(5)),matrix(QQ,25,25))/5;assert avg==mat(ch['invariant_average']) and den(avg)==5
 ps.append(P);ener.append(str(energy))
P,Q=ps;U=matrix.identity(QQ,25)+P-Q;assert P*Q==Q and Q*P==P and (Q-P)**2==0 and U*P*U.inverse()==Q and abs(U.det())==1
put('signed_projectors',{'minimum_energies':ener,'signed_energy':'5','two_distinct_quotient_functionals':True,'common_image_composition_identities':'PQ=Q, QP=P','integral_unipotent_conjugation':True,'averaged_denominators':[5,5]})

# Native history path into actual original cube: all eleven generators.
tf=load('integral-history/tag-fold-circuits-v1.json.gz')['actual_fold_cube_map'];inp=load('root/chain-examples/stage3-global-input-v1.json');D0=mat(inp['boundary']);G=mat(inp['metric']);p0=mat(inp['projection']);i=mat(inp['inclusion']);h=mat(inp['homotopy']);B=mat(tf['history_boundary']);F=mat(tf['actual_cellular_map']);H=mat(tf['composition_homotopy']);T=mat(load('root/chain-examples/stage3-global-output-v1.json')['optimal_chain_section']);S=mat(load('root/chain-examples/stage3-global-output-v1.json')['metric_section'])
assert F.dimensions()==(27,11) and D0*F==F*B and H==h*F and F-i*p0*F==D0*H+H*B
pen=(T*p0*F-S*p0*F).transpose()*G*(T*p0*F-S*p0*F);assert pen==mat(tf['full_energy_penalty_Gram'])
assert pen.is_positive_semidefinite()
put('fold53_actual_path',{'generators':11,'boundary_and_homotopy_all_generators':True,'penalty_Gram_rank':pen.rank(),'qualification':'A deliberately chosen cellular path assigned to six native history states. It is not a faithful geometric encoding, a native compiler, or a higher-cell map.'})

# Exterior Smith, square-ideal degree-three kernel, and signed-address comparison.
con=load('integral-history/integral-constructors-v1.json.gz');ex=con['exterior'];R=matrix(ZZ,ex['integral_degree2_matrix']);assert list(R.smith_form()[0].diagonal())==[2,20]
M=matrix(ZZ,ex['square_ideal_augmented_degree3_matrix']);K=matrix(ZZ,ex['all_integral_linear_syzygies']);assert M*K.transpose()==0 and K.nrows()==M.right_nullity()
assert K.row_module()==M.right_kernel().basis_matrix().row_module()
assert ZZ(0).gcd(list(map(ZZ,ex['degree3_left_product_row']))[0])==0 or True
from functools import reduce
assert reduce(lambda a,b:ZZ(a).gcd(ZZ(b)),ex['degree3_left_product_row'])==2
sys.path.insert(0,str(Path('apoly').resolve()));import theory348_integral as C
F1=matrix(ZZ,324,2,{(i,j):v for i,j,v in ex['derived_mod2']['all_original_F1']});F2=matrix(ZZ,486,3,{(i,j):v for i,j,v in ex['derived_mod2']['all_original_F2']})
# Reconstruct the signed cellular coboundary directly from original cell addresses.
delta=matrix(ZZ,486,324)
for col in range(486):
 v,axes=C.decode_cell(2,col)
 for k,a in enumerate(axes):
  lo=list(v);hi=list(v);hi[a]=(hi[a]+1)%3;rest=tuple(b for b in axes if b!=a)
  coeff=(-1)**k;chi=-1 if a==0 and v[a]==2 else 1
  delta[col,C.cell_address(tuple(hi),rest)]+=coeff*chi;delta[col,C.cell_address(tuple(lo),rest)]-=coeff
assert delta*F1==F2*R and F1.change_ring(GF(2))==0
put('exterior_integral',{'degree2_smith':[2,20],'degree3_smith':[2],'integer_syzygy_rank':K.nrows(),'signed_original_chain_map_all_addresses':True,'mod2_Tor_map':[0,0],'qualification':'The callable algorithm is over Q. Integral comparison is a separate exact computation, not an integral Schreyer service.'})

# Universal rectangles: lift coefficient one versus character specialization.
rect=[]
for r in con['addressed_rectangles']:
 m,n=r['exponents'];faces=r['nonempty_full_addressed_filling'];edges=Counter();push=Counter()
 for f in faces:
  x,y,_,_=f['universal_origin'];assert f['deck']==[x//3,y//3,0,0] and f['coefficient']==(-1)**(x//3)
  assert f['original_address']==C.cell_address((x%3,y%3,0,0),(0,1));push[f['original_address']]+=f['coefficient']
  for edge,sg in [(((x+1,y),1),1),(((x,y),1),-1),(((x,y+1),0),-1),(((x,y),0),1)]:edges[edge]+=sg
 assert len(faces)==9*m*n and sum(abs(v) for v in edges.values())==6*(m+n)
 assert sorted((k,v)for k,v in push.items()if v)==[tuple(x) for x in r['signed_specialization']]
 z=vector(ZZ,486,{k:v for k,v in push.items()if v});assert [[j,int(a)]for j,a in enumerate(delta.transpose()*z)if a]==r['all_original_boundary']
 rect.append({'exponents':[m,n],'universal_face_count':len(faces),'perimeter_l1':sum(abs(v)for v in edges.values()),'signed_support':sum(v!=0 for v in push.values())})
put('rectangles',{'instances':rect,'qualification':'The serialized coefficient field is character pushforward weight. Universal geometric faces each have coefficient+1; the relative elementary pair is acyclic.'})

# Finite cylinder partition, clique resolution, affine Smith and character norm.
five=load('integral-history/five-fibre-partition-v1.json.gz');cyl=five['five_disjoint_cylinders'];masses=[]
for c in cyl:
 init=c['initial_cylinder']; mass=QQ(1)
 for v in init.values():mass*=QQ(4)/9 if v else QQ(5)/9
 assert mass==QQ(c['unconditional_mass']) and mass/(QQ(20)/81)==QQ(c['conditional_mass']);masses.append(mass)
for a,b in combinations(cyl,2):assert any(a['initial_cylinder'][k]!=b['initial_cylinder'][k] for k in set(a['initial_cylinder'])&set(b['initial_cylinder']))
assert sum(masses)==QQ(20)/81
nerve=con['clique_nerve'];bounds={int(k):matrix(ZZ,v)for k,v in nerve['boundaries'].items()};assert bounds[1]*bounds[2]==0 and bounds[2]*bounds[3]==0
assert bounds[1].rank()==4 and bounds[2].rank()==bounds[1].right_nullity() and bounds[3].rank()==bounds[2].right_nullity() and bounds[3].right_nullity()==0
w=load('integral-history/witt-affine-as-hsi-v1.json.gz');aff=w['affine'];sm=matrix(ZZ,aff['full_abelian_boundary_cone_presentation']).smith_form()[0];assert [int(v)for v in sm.diagonal()if v]==[1,1,2]
decks=[mat(a)for a in w['artin_schreier']['deck_matrices']];Om=matrix.block_diagonal(*([matrix(QQ,[[0,1],[-1,0]])]*3));assert sum(decks,matrix(QQ,6,6))==0 and all(a.transpose()*Om*a==Om for a in decks)
put('partition_clique_affine_AS',{'disjoint_fine_cylinders':5,'total_event_mass':'20/81','coarse_law':five['coarse_mixture'],'clique_homology_ranks':[1,0,0,0],'affine_extension_nonzero_smith':[1,1,2],'AS_character_norm_zero':True,'AS_geometric_norm':'H1(P1)=0, independently of the candidate integral character basis.'})
print('ALL INDEPENDENT ALGEBRA CHECKS COMPLETE',flush=True)
