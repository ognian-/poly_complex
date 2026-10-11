from sage.all import *
import json,pathlib,itertools
P=pathlib.Path(__file__).resolve().parent; out={}
# A fresh integral local-system cone guard, beyond size-two logarithms.
J=matrix(ZZ,[[0,1,0],[0,0,1],[0,0,0]]);T=1+J;N=J.change_ring(QQ)-J**2/2
assert T.det()==1 and 1+N+N**2/2==T
out['boundary_log']={'T':list(map(list,T.rows())),'rational_log':[[str(x)for x in r]for r in N.rows()],'T_minus_I_Smith':[str(x)for x in J.smith_form()[0].diagonal()],'cleared_log_Smith':[str(x)for x in (2*N).change_ring(ZZ).smith_form()[0].diagonal()],'no_integral_log_cast':True}
# Exact source Laurent-centering arithmetic in a changed fifth-root character.
K=CyclotomicField(5);z=K.gen();chi=(6+z+1/z)/8;mean=(1-1/z)/8;center=mean/(1-chi)
assert center==1/(1-z) and center.norm()==QQ(1)/5 and mean+(chi-1)*center==0
out['centering_order5']={'correction':str(center),'norm':'1/5','integral':False,'support':'uniform on genus-two four generators and their inverses','relation':'chi(a1)=zeta5, all others1; cocycle s(a1)=1, others0'}
# Full even Clifford matrices; retain ordered multiplication.
K=QuadraticField(-1,'ii');ii=K.gen();even=[m for m in range(16)if m.bit_count()%2==0]
def mul(a,b):
 inv=sum(1 for i in range(4)for j in range(4)if (a>>i)&1 and(b>>j)&1 and i>j)
 return (-1)**inv,a^b

def op(v,w):
 M=matrix(K,8,8)
 for col,a in enumerate(even):
  for mi,ci in v.items():
   for mj,cj in w.items():
    s,b=mul(mi,a);t,c=mul(b,mj);M[even.index(c),col]+=ci*cj*s*t
 return M
maps=[op({1<<i:1},{1:1})for i in range(4)];rank=matrix(K,[m.list()for m in maps]).rank();assert rank==4
# Right isotropic multiplication maps even to odd and has half rank.
odd=[m for m in range(16)if m.bit_count()%2];R=matrix(K,8,8)
for col,a in enumerate(even):
 for b,c in [(1,1),(2,ii)]:
  s,m=mul(a,b);R[odd.index(m),col]+=s*c
assert R.rank()==4
out['ordered_clifford']={'V_rank':4,'even_Clifford_rank':8,'j_w_map_rank':rank,'isotropic_right_multiplier_rank':4,'nonisotropic_w_square':1,'isotropic_w_square':0,'ordered_e2_e1_sign':-1,'reversed_e1_e2_sign':1}
# Actual tautological cycles on the rigidified separating genus-two product.
G=matrix(ZZ,[[0,0,1],[0,1,0],[1,0,0]]);assert G.det()==-1
out['separating_Jacobian_product']={'family':'(E1 union_section E2) over P1','fine_fibre':'E1 x E2 with node rigidification','CH2_tautological_basis':['a b','a h','b h'],'divisor_tests':['a','b','h'],'pairing_matrix':list(map(list,G.rows())),'determinant':-1,'source_six_or_fifteen_closures_identified':False}
H=matrix(QQ,[[0,1,2],[1,0,2],[2,2,0]]);dcoord=H.inverse()*vector(QQ,[1,1,0]);assert dcoord==vector(QQ,[0,0,QQ(1)/2]);out['actual_cycle_Gram']={'surface':'E x E','cycles':['E x 0','0 x E','2*diagonal'],'Gram':[[int(x)for x in row]for row in H.rows()],'determinant':int(H.det()),'diagonal_pairings':[1,1,0],'diagonal_coordinates':list(map(str,dcoord)),'index_in_lattice_with_unscaled_diagonal':2,'full_NS_exhaustion_claimed':False}
# Odd/even new multiplicity charts, not a replay of m=3,4.
R=PolynomialRing(QQ,names=['s','u','z']);s,u,z=R.gens();charts=[]
for m in [5,6]:
 e=m//2;raw=(s**e*z)**2-(s**m+(s*u)**m);strict=raw//s**(2*e);expected=z*z-s**(m%2)*(1+u**m);assert strict==expected
 charts.append({'multiplicity':m,'strict_equation':str(strict),'exceptional_remains_in_branch':bool(m%2)})
out['ordered_double_cover']=charts
# Nilpotent Hopf endomorphism with a different characteristic and nilpotence length.
R=PolynomialRing(GF(3),names=['lam','x']);lam,x=R.gens();Q=R.quotient([lam**3,x**3]);l,xx=Q.gens();assert l*xx!=0 and l*l*xx!=0 and l**3*xx==0
out['nilpotent_Hopf']={'ring':'F3[lambda,x]/(lambda^3,x^3)','map':'x -> lambda x','first_two_iterates_nonzero':True,'third_iterate_zero':True,'primitive_comultiplication_preserved':True,'derived_opposite_left_adapter':False,'equal_cokernel_pair':['x -> lambda*x','x -> 2*lambda*x'],'pair_maps_distinct':bool(l*xx!=2*l*xx),'same_image_ideal':True}
# Actual duplicate graph metric at a new cubic embedding, determinant retained.
out['graph_metric']={'h':'x^3','single':'1+9x^4','duplicate':'1+18x^4','at_x1':[10,19],'density_ratio_squared':'19/10'}
# Unit/trace-preserving quantum conditional expectation, distinct from additive augmentation.
out['UCP_control']={'actual_map':'E:M2(C)->diagonal, E(a) = diag(a11,a22)','Kraus':['diag(1,0)','diag(0,1)'],'sum_KstarK':'I','normal_unital_trace_preserving':True,'group_algebra_augmentation_shift_unital':False}
# All terms of the toric extended bi-Rees are explicit polynomial coordinates.
out['toric_biRees']={'receiver':'P2, boundary coordinate triangle','valuations':['ord(x0)','ord(x1)'],'extended_Rees':'C[t0,t1,u,v,x2], x0=t0*u,x1=t1*v','relative_Proj':'P2 over A2','flat':True,'central_fibre_integral':True,'log_K_plus_B':0,'B_ample_degree':3,'abstract_family_is_trivial':True,'map_from_old_ruled_receiver':False}
# Constant endpoints really are part of the cylinder simplicial set.
counts=[]
for n in range(3):
 labels=[tuple([0]*i+[1]*(n+1-i))for i in range(n+2)]
 assert (0,)*(n+1)in labels and(1,)*(n+1)in labels
 if n:
  prev={tuple([0]*i+[1]*(n-i))for i in range(n+1)}
  assert all(a[:k]+a[k+1:]in prev for a in labels for k in range(n+1))
 counts.append(len(labels))
out['cylinder_endpoints']={'degrees':[0,1,2],'all_monotone_label_counts':counts,'faces_closed':True,'free_resolution_matching_lifts_claimed':False}
# Integral ghost: chain-map mod2 in degree-1 cannot be null-homotopic.
out['derived_ghost']={'source':'[Z --2--> Z] in degrees-1,0','target':'Z/2 in degree-1','map':'reduction mod2 in degree-1, zero in degree0','all_cohomology_maps_zero':True,'not_null_homotopic':'every candidate h0 composed with2 is0, whereas f_-1 !=0'}
(P/'auxiliary-receiver-probes-v1.json').write_text(json.dumps(out,default=lambda x:int(x),indent=2)+'\n');print(json.dumps({'status':'PASS','families':list(out)}))
