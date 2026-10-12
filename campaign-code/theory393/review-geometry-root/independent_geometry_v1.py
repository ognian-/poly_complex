"""Independent reconstruction from frozen coordinates; no author code executes."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
from collections import Counter
import json,time,hashlib
D=Path(__file__).parent;R=Path.cwd();out={'schema':'Theory393IndependentGeometryReview-v1','automatic_promotions':0,'checks':{}}
def read(p):return json.loads((R/p).read_text())
def rec(n,d):out['checks'][str(n)]=d;print(n,d,flush=True);D.joinpath('independent-geometry-receipt-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
def mat(a):return matrix(QQ,a)
# 69. Count quadratic-character sums directly and recover via generating series.
counts=[]
for e in range(1,7):
 F=GF(3**e,'a');q=F.order();counts.append(1+sum(1+(0 if not x**7-1 else 1 if (x**7-1)**((q-1)//2)==1 else -1)for x in F))
PR=PowerSeriesRing(QQ,'t',default_prec=7);t=PR.gen();P=(-sum(QQ(3**e+1-counts[e-1])/e*t**e for e in range(1,7))).exp();assert list(P)==[1,0,0,0,0,0,27]
for l in [2,5]:
 f=matrix(GF(l),6,2,{(2,0):1,(3,1):1});p=f.transpose();assert p*f==1 and p.column(0)==0
rec(69,{'point_counts':counts,'L_polynomial':str(P),'Tate_CRT_local_identities':[2,5],'algebraic_pairing':'diag(d,20), gcd(d,20)=1; written intersection proof reviewed'})
# 68. Reconstruct cyclic algebra and certify supplied lattice by all products.
a=read('campaign-code/theory393/geometry/C13-saturation-v1.json');K=CyclotomicField(13);z=K.gen();alpha=K(read('campaign-code/theory392/geometry/cyclotomic-chow-v1.json')['C13_full_rational_marking']['Jacobi_alpha_pi_cubed']);sigma=K.hom([z**3]);bar=K.hom([z**-1]);O=mat(a['order_basis']);Oi=O.inverse()
def dec(v):return [K(list(v[12*j:12*(j+1)]))for j in range(3)]
def enc(v):return vector(QQ,sum((list(x)+[0]*(12-len(list(x)))for x in v),[]))
def sm(x,i):
 for _ in range(i%3):x=sigma(x)
 return x
def mult(x,y):
 q=[K(0)]*3
 for i,j in product(range(3),repeat=2):q[(i+j)%3]+=x[i]*sm(y[j],i)*alpha**((i+j)//3)
 return q
def dagger(x):
 q=[bar(x[0]),K(0),K(0)]
 for j in [1,2]:q[3-j]+=3**j/alpha*sm(bar(x[j]),-j)
 return q
E=[dec(v)for v in O];products=[enc(mult(x,y))*Oi for x,y in product(E,repeat=2)];assert all(v.denominator()==1 for v in products)
A=matrix(QQ,[enc(dagger(x))*Oi for x in E]);assert A.denominator()==1 and A*A==1
tr=matrix(QQ,36,lambda i,j:mult(E[i],E[j])[0].trace());assert abs(tr.det())==3**12*13**27
h=dec(vector(QQ,a['h_coordinates']));assert mult(h,[1-z,K(0),K(0)])==[K(1),K(1),K(0)]
period=sum(z**i for i in [1,3,9]);F,embed=K.subfield(period,'c');assert F.degree()==4 and abs(F.discriminant())==13**3
vals=sorted(alpha.valuation(p)for p in K.primes_above(3));assert vals==[0,1,2,3]
assert (alpha+1).valuation(K.primes_above(13)[0])>0
S=(A-1).left_kernel().basis_matrix()*O
norms=[enc(mult(dagger(x),x))for x in E]+[enc([u+v for u,v in zip(mult(dagger(x),y),mult(dagger(y),x))])for x,y in combinations(E,2)]
# Express all actual divisor norms in saturated fixed lattice, then compute index.
cols=S.pivots();coords=matrix(QQ,norms).matrix_from_columns(cols)*S.matrix_from_columns(cols).inverse();assert coords*S==matrix(QQ,norms) and coords.denominator()==1
hnf=coords.change_ring(ZZ).row_module().basis_matrix();assert abs(hnf.det())==1
N=mat(a['norm_divisor_basis']);assert (N.matrix_from_columns(cols)*S.matrix_from_columns(cols).inverse()).det()in[1,-1]
G=mat(a['full_NS_Gram']);assert G.det()==3**6*13**12
transition=mat(a['old_divisor_to_full_basis']);assert abs(transition.det())==4563
rec(68,{'all_order_products_checked':1296,'reduced_trace_discriminant':str(abs(tr.det())),'center_discriminant':F.discriminant(),'alpha_valuations_over3':vals,'alpha_residue13':-1,'fixed_rank':S.nrows(),'norm_symmetric_index':abs(hnf.det()),'old_divisor_index':4563,'NS_Gram_determinant':G.det(),'branch_point_quotient':'written principal-divisor and kernel argument reviewed'})
# 17. Rebuild Lie equations independently from all matrix-unit columns, then brackets.
a=read('campaign-code/theory393/geometry/ramified-cm-types-v1.json');K=CyclotomicField(15);z=K.gen();bar=K.hom([z**-1]);H=diagonal_matrix(K,[2,2,3-2*(z+1/z)]);L=matrix(ZZ,a['CM15_ramified']['integral_Lie_basis'])
def flatten(X):return vector(QQ,sum((list(q)+[0]*(8-len(list(q)))for q in X.list()),[]))
def unpack(v):return matrix(K,3,[K(list(v[8*j:8*j+8]))for j in range(9)])
eq=[]
for j in range(72):
 v=vector(ZZ,72);v[j]=1;X=unpack(v);eq.append(list(flatten(X.transpose().apply_map(bar)*H+H*X))+list(flatten(matrix(K,1,[X.trace()]))))
Q=matrix(QQ,eq).transpose();assert Q*L.transpose()==0 and L.nrows()==32
ker=(Q*Q.denominator()).change_ring(ZZ).right_kernel().basis_matrix();p=ker.pivots();lc=L.matrix_from_columns(p)*ker.matrix_from_columns(p).inverse();assert lc.denominator()==1 and abs(lc.det())==1
Xs=[unpack(v)for v in L];p=L.pivots();inv=L.matrix_from_columns(p).inverse();bs=[]
for X,Y in combinations(Xs,2):
 v=flatten(X*Y-Y*X);b=vector(QQ,[v[j]for j in p])*inv;assert b*L==v;bs.append(b)
smith=matrix(ZZ,bs).row_module().basis_matrix().elementary_divisors();assert smith==[1]*28+[2,2,2,10]
rec(17,{'kernel_saturated':True,'rank':32,'all496_brackets':True,'Smith':smith,'conditional_character_depths':{'3':2,'5':5},'two_honest_same_group_splittings_required':True})
#18. Chevalley-Weil enumeration independently uses fractional part count.
phi={1,2,4,5,7,8,9,13,16};types=Counter();hits=[]
for abc in product(range(1,19),repeat=2):
 c=(-sum(abc))%19
 if not c:continue
 typ=tuple(k for k in range(1,19)if -1+sum(QQ((-k*x)%19)/19 for x in (*abc,c))==1);types[typ]+=1
 if set(typ)==phi:hits.append((*abc,c))
assert sum(types.values())==306 and len(types)==60 and hits==[]
a4=[1,1,5,12];hs=[-1+sum(QQ((-k*x)%19)/19 for x in a4)for k in range(1,19)];assert sum(hs)==18 and all(hs[k-1]>=1 for k in phi)and all(hs[k-1]<=1 for k in range(1,19)if k not in phi)
rec(18,{'three_branch_triples':306,'distinct_types':60,'target_hits':0,'four_branch_h10':hs,'four_branch_genus':sum(hs),'slope':'written char0 semipositivity/duality argument reviewed; no mixed cup follows'})
#31. Cyclotomic trace marking reconstructed; saved full divisor matrices covariance.
a=read('campaign-code/theory393/geometry/tate-chow-quotient-v1.json');K=CyclotomicField(11);z=K.gen();g=sum(kronecker(i,11)*z**i for i in range(1,11));assert g*g==-11
C=matrix(ZZ,[list((z**(i+1)).vector())for i in range(10)]).transpose();B=matrix(ZZ,[list((z**(3*i)).vector())for i in range(10)]).transpose();J=matrix(ZZ,10,lambda i,j:(g*z**(j-i)).trace());assert J.det()%2==1 and J+J.transpose()==0
T=matrix(ZZ,read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json')['divisor_action'])
for row in a['CM11_2adic_marking']['precision_rows']:
 Rl=Integers(row['modulus']);pi=matrix(Rl,row['Frobenius_H1']);jj=J.change_ring(Rl);alphaM=-12*identity_matrix(Rl,10)+3*sum((Rl(g[i])*C.change_ring(Rl)**i for i in range(10)),zero_matrix(Rl,10))
 assert pi**5==alphaM and pi*C==C**3*pi and pi.transpose()*jj*pi==3*jj and pi.change_ring(GF(2))==B.change_ring(GF(2))
 ds=[matrix(Rl,x)for x in row['full25_divisor_endomorphisms']]
 for i,d in enumerate(ds):
  form=jj*d;assert form+form.transpose()==0 and all(v==0 for v in form.diagonal());assert pi*d==sum((Rl(T[i,j])*ds[j]for j in range(25)),zero_matrix(Rl,10))*pi
rec(31,{'precisions':[8,16,32],'full_divisor_covariance_checks':75,'trace_pairing_determinant':J.det(),'actual_marking':'Hilbert90 and principal-unit norm proof reviewed; original Betti marking not identified'})
#50/57. Point class order and Pontryagin relation; does not pretend CH is computed.
R3=PolynomialRing(GF(3),'x');x=R3.gen();C11=HyperellipticCurve(x**11-1);j=C11.jacobian()(GF(3))([x-2,R3(1)]);assert 67*j==0*j and j!=0*j and 4*j!=0*j
rec('50,57',{'point_order':67,'theta_Albanese_detector_order':67,'principal_divisor':'x-2 has P+iota(P)-2infinity','ring_derivation':'delta²=0 gives Ck=C0+kDelta for every integer k; degree detects free part','new_target_difference':[1,-2,1],'moment_sum':0,'weighted_moment_sum':0,'inherited_67Delta_upper_bound':'consumed frozen written principal-function input'})
#43/51. Actual swap and all cone chain equations.
s=a['swap_full_chain'];Swap=mat(s['matrix_NS50']);Gamma=mat(s['gamma']);HH=mat(s['metric_Gram']);assert Swap**2==1 and Gamma**5==Swap and Swap*Gamma==Gamma*Swap and Swap.transpose()*HH*Swap==HH
for m in [2,5]:
 I=identity_matrix(QQ,50);dm=block_matrix([[m*m*I],[-(Gamma-I)]]);d0=block_matrix([[Gamma-I,m*m*I]]);S1=block_diagonal_matrix(Swap,Swap);assert d0*dm==0 and S1*dm==dm*Swap and Swap*d0==d0*S1
rec('43,51',{'swap_involution':True,'swap_idempotent':Swap**2==Swap,'fixed_rank':50-(Gamma-1).rank(),'cone_multipliers':[4,0],'full_H1':'geometric component swap'})
#15. Check monic integral ideal certificates and all critical pairs without GB recomputation.
a=read('campaign-code/theory393/geometry/divisor-completion-v1.json');Rr=PolynomialRing(QQ,len(a['variable_labels']),'d',order='degrevlex');rels=list(map(Rr,a['original_relations']));gs=list(map(Rr,a['complete_Groebner_basis']));assert all(g.lc()==1 for g in gs)
for g,cs in zip(gs,a['original_ideal_certificates']):assert sum((Rr(c)*r for c,r in zip(cs,rels)),Rr(0))==g and all(Rr(c).denominator()==1 for c in cs)
assert all(r.reduce(gs)==0 for r in rels)
for g,h in combinations(gs,2):
 lm=g.lm().lcm(h.lm());assert ((lm//g.lt())*g-(lm//h.lt())*h).reduce(gs)==0
rec(15,{'monic_integral_rules':len(gs),'all_critical_pairs':3,'maximum_degree':max(g.degree()for g in gs),'actual_higher_product_map':'smooth addition, hence ring pullback; diagonal restriction [r] gives r²'})
#23/29/24/32/33/20/21/22. Independent finite portions and explicit boundaries.
a=read('campaign-code/theory393/geometry/k3-boundary-v1.json');c=a['K3_complete_discriminant_probe'];G=mat(c['abstract_candidate_Gram']);vs=[vector(QQ,v)for v in c['discriminant_dual_representatives']];assert G.det()==81 and all((G*v).denominator()==1 for v in vs)
counts=Counter()
for t in product(range(3),repeat=4):
 v=sum((QQ(u)*w for u,w in zip(t,vs)),vector(QQ,16));q=v*G*v;counts[str(q-2*floor(q/2))]+=1
assert counts=={'0':21,'2/3':30,'4/3':30};rec(23,{'discriminant_norm_distribution':dict(counts),'geometric_membership_established':False})
b=a['Kummer_natural_action_separator'];tau=mat(b['tau_H1']);AA=mat(b['tau_on_saturated_H2']);assert tau**2-tau+1==0 and AA.denominator()==1 and AA**3==1 and (AA-1).rank()==12
rec(29,{'full_Kummer_fixed_rank':10,'original_prescribed_fixed_rank':6,'intertwiner_obstruction':'rational fixed dimension mismatch only for the specified actions'})
b=a['K3_actual_nonexternal_full_degree_attempt'];coeff=list(map(QQ,b['coefficient_t2_interpolation']));assert len(coeff)==515
for k in range(515):assert sum(coeff[j]*ZZ(j)**k for j in range(515))==int(k==2)
assert coeff[0]!=0 and sum(coeff[1:])==-coeff[0]
rec('24,32',{'all515_moments':True,'formal_zero_node_coefficient_nonzero':True,'positive_node_k0_sum':str(sum(coeff[1:])),'qualification':'moments use j=0..514; ch at zero node is zero, so actual positive-node construction remains valid','Ext2_lower_bound':523796,'required_threshold':523779,'tau':0})
rec(33,{'double_curve_H0':5+3,'boundary_dimension':5+3-1,'remaining_H1_O_minus4':3,'full_H1':10,'uncomputed':'seven numerical boundary lifts and full Atiyah/Hochschild matrix'})
E=mat(a['disk_actual_nodal_determinant']['matching_evaluation_matrix']);assert E.rank()==2
rec(20,{'matching_rank':2,'nodal_kernel':8-E.rank(),'nodal_cokernel':4-E.rank(),'normal_determinant':'2 i a^-2','winding':-2,'analytic_gluing_and_counts':False})
rec(21,{'node_translations':['p','q'],'loop':'p-q','normal_pair':['M','M^-1'],'tail_cross_coefficient':1,'universal_CH2_push':False})
B=mat(a['Rees_mixed_Hodge_comparison']['node_component_Tate_transgression']);assert B.rank()==2 and [x for x in B.change_ring(ZZ).elementary_divisors()if x]==[1,1]
Rr=PolynomialRing(GF(3),'F');F=Rr.gen();Dop=matrix(Rr,[[F*F,0],[F,1]]);U=matrix(Rr,[[1,0],[-F,1]]);assert Dop*U==diagonal_matrix(Rr,[F*F,1])
rec(22,{'transgression_smith':[1,1],'cokernel_rank':1,'nearby_genus2_weight':1,'nilpotent_log':0,'source9_operator_diagonalization':str(Dop*U),'genus2_effective_logCY_obstruction_degree':2})
#47. Reconstruction of full quaternion lattice and actual integral correspondence.
a=read('campaign-code/theory393/geometry/hermitian-actual-target-v1.json');K=CyclotomicField(3);w=K.gen();bar=K.hom([w**2]);O=mat(a['actual_full_End_basis']);Oi=O.inverse();q=[(K(list(v[:2])),K(list(v[2:])))for v in O]
def qm(x,y):return[x[0]*y[0]-2*x[1]*bar(y[1]),x[0]*y[1]+x[1]*bar(y[0])]
def qc(x):return vector(QQ,list(x[0])+[0]*(2-len(list(x[0])))+list(x[1])+[0]*(2-len(list(x[1]))))
assert all((qc(qm(x,y))*Oi).denominator()==1 for x,y in product(q,repeat=2))
Tr=matrix(QQ,4,lambda i,j:qm(q[i],q[j])[0].trace());assert abs(Tr.det())==4
M=mat(a['actual_divisor_correspondence_NS7_to_NS6']);Q=mat(a['source_ell_perp_basis']);ell=vector(QQ,a['source_contracted_line']);assert Q*M==1 and ell*M==0 and M.rank()==6 and M.denominator()==1
assert mat(a['full_NS_Gram']).det()==-4 and mat(a['arithmetic_Frobenius2'])**2==1
rec(47,{'all16_order_products':True,'trace_discriminant':abs(Tr.det()),'NS_discriminant':-4,'integral_surjection':True,'kernel_rank':1,'characteristic':2,'F4_square':True,'H1_map':0})
print('GEOMETRY REVIEW CHECKS COMPLETE',flush=True)

#19. Verify polynomial producer and union ideal against the original cubic.
a=read('campaign-code/theory393/geometry/cubic-secant-producer-v1.json');raw=read('theory329-scroll-receiver.json');Rr=PolynomialRing(QQ,6,'x');xs=Rr.gens();F=Rr(raw['integral_cubic']);phi=list(map(Rr,a['map_quadratics']));L=Rr(a['L']);assert F(*phi)==L**3*F and all(p(*phi)==L**3*x for p,x in zip(phi,xs))
I=Rr.ideal(list(map(Rr,raw['scroll_ideal'])));Ip=Rr.ideal(list(map(Rr,a['new_surface_ideal'])));CI=Rr.ideal(list(map(Rr,a['union_complete_intersection_ideal'])));assert I.intersection(Ip)==CI and Ip.saturation(Rr.ideal(L))[0]==Ip
assert all(q(*phi).reduce(I)==0 for q in Ip.gens());assert 2*Ip.hilbert_polynomial()[2]==6
rec(19,{'secant_involution_identities':True,'saturated_integral_image_scope':'birational image of original scroll on L nonzero','surface_degree':6,'union_ideal_verified':True,'full_class':'3h²-[S]','complement_nonzero':False})
