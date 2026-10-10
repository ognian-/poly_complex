import itertools, json, hashlib, pathlib, datetime
from fractions import Fraction as Q

P=pathlib.Path(__file__).resolve().parent
def pin(p):
    b=pathlib.Path(p).read_bytes()
    return dict(path=str(pathlib.Path(p).relative_to(pathlib.Path.cwd())),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return list(map(list,zip(*A)))
def neg(A):return [[-x for x in r]for r in A]

# Exact signed symplectic form, with source Omega=-omega_can.
W=[[0]*6 for _ in range(6)]
for a,b,c in [(0,1,1),(2,3,-1),(4,5,1)]:W[a][b]=c;W[b][a]=-c
I=[[1,0,0,0,0,0],[0,-1,1,0,1,0],[0,0,0,0,1,0],[-1,0,0,0,0,1],[0,0,1,0,0,0],[1,0,0,1,0,0]]
assert mul(I,I)==[[int(a==b)for b in range(6)]for a in range(6)]
assert mul(mul(tr(I),W),I)==neg(W)
W_bad=[r[:]for r in W];W_bad[0][1]=-1;W_bad[1][0]=1
assert mul(mul(tr(I),W_bad),I)!=neg(W_bad)

# All three nonzero theta marks and coherent divisor differences.
marks=[(Q(1,2),Q(0)),(Q(0),Q(1,2)),(Q(1,2),Q(1,2))]
assert len(set(marks))==3 and all((2*a)%1==0 and (2*b)%1==0 for a,b in marks)
div_vectors={(i,j):[2*int(k==i)-2*int(k==j)for k in range(3)]for i in range(3)for j in range(3)}
for i,j,k in itertools.product(range(3),repeat=3):
    assert [x+y for x,y in zip(div_vectors[i,j],div_vectors[j,k])]==div_vectors[i,k]
nielsen_powers=[]
for k in range(-12,13):
    mark=(Q(1,2), Q(k+1,2)%1)
    assert mark==((Q(1,2),Q(1,2))if k%2==0 else(Q(1,2),Q(0)))
    nielsen_powers.append(dict(power=k,pulled_theta_mark=[str(x)for x in mark],nonzero_torsion_difference=bool(k%2)))

# Literal lattice law controls for both distinct circle-bundle lifts.
def product(u,v):
    a,b,c=u;d,e,f=v
    return(a+d,b+e,c+f+2*a*e)
def lift(u,k):
    a,b,c=u
    return(a,a+b,c+a*a+k*a)
group_checks=0
for u in itertools.product(range(-2,3),repeat=3):
    for v in itertools.product(range(-1,2),repeat=3):
        for k in (0,1):
            assert lift(product(u,v),k)==product(lift(u,k),lift(v,k));group_checks+=1
F_H1=[[1,0,0],[1,1,0],[0,0,1]]
G_H1=[[1,0,0],[1,1,0],[-1,0,1]]
F_inv=[[1,0,0],[-1,1,0],[0,0,1]]
G_inv=[[1,0,0],[-1,1,0],[1,0,1]]
Id=[[int(i==j)for j in range(3)]for i in range(3)]
assert mul(F_H1,F_inv)==Id and mul(G_H1,G_inv)==Id
assert F_inv[2][0]%2!=G_inv[2][0]%2
assert [r[:2]for r in F_inv[:2]]==[r[:2]for r in G_inv[:2]]

# Primitive CM type and full Fourier spectral support over Q(zeta_11).
S=set(range(1,6));minus={(-a)%11 for a in S}
assert S.isdisjoint(minus)and S|minus==set(range(1,11))
type_actions={str(a):sorted({a*s%11 for s in S})for a in range(1,11)}
stabilizer=[a for a in range(1,11)if {a*s%11 for s in S}==S]
assert stabilizer==[1]
QR={a*a%11 for a in range(1,11)}
assert S!=QR and S!=set(range(1,11))-QR
def reduce_cyclotomic(v):
    # zeta^10 = -(1+...+zeta^9), no floating arithmetic.
    return [v[a]-v[10]for a in range(10)]
fourier=[]
for j,k in itertools.product(range(1,11),repeat=2):
    v=[0]*11
    for a in range(11):v[((k-j)*a)%11]+=1
    rv=reduce_cyclotomic(v);expect=[11*int(a==0 and j==k)for a in range(10)]
    assert rv==expect;fourier.append(dict(projector=j,input_character=k,rank=int(j==k)))
supports=[];vanishing=0
for a,b,c,d in itertools.product(range(1,11),repeat=4):
    coeff=[0]*11
    if c==(-a)%11 and d==(-b)%11:coeff[d]-=1
    if d==(-a)%11 and c==(-b)%11:coeff[0]+=1
    red=reduce_cyclotomic(coeff)
    if any(red):supports.append(dict(ordered_labels=[a,b,c,d],coefficient_over_kappa_a_kappa_b=red))
    else:vanishing+=1
assert len(supports)==190 and vanishing==9810
assert next(s for s in supports if s['ordered_labels']==[1,2,10,9])['coefficient_over_kappa_a_kappa_b'][9]==-1
assert next(s for s in supports if s['ordered_labels']==[1,2,9,10])['coefficient_over_kappa_a_kappa_b'][0]==1

fano_samples=[]
for a in [Q(0),Q(1,2),Q(999,1000)]:
    bound=-2+2*a;assert bound<0
    fano_samples.append(dict(klt_negative_section_coefficient=str(a),anticanonical_intersection_upper_bound=str(bound)))
gysin=[dict(chern_degree=n,H1_free_rank=2,H2_free_rank=2,H2_torsion_order=n,H3_free_rank=1)for n in (1,2,3)]
assert gysin[0]['H2_torsion_order']!=gysin[1]['H2_torsion_order']

# New followup probes, each with explicit receiver/field boundaries.
M=[[Q(1 if a*j%11 in S else -1)for j in range(1,6)]for a in range(1,11)]
w=[r[:]for r in M];rank=0;pivots=[]
for c in range(5):
    k=next((k for k in range(rank,len(w))if w[k][c]),None)
    if k is None:continue
    w[rank],w[k]=w[k],w[rank];v=w[rank][c];w[rank]=[x/v for x in w[rank]]
    for i in range(len(w)):
        if i!=rank:
            v=w[i][c];w[i]=[a-v*b for a,b in zip(w[i],w[rank])]
    pivots.append(c);rank+=1
assert rank==5

def cm_mul(A,B):
    C=[0]*11
    for i,a in enumerate(A):
        for j,b in enumerate(B):C[(i+j)%11]+=a*b
    return C

def sine_difference(j):
    v=[0]*11;v[(6*j)%11]+=1;v[(-6*j)%11]-=1;return v

def triple_sine(j):
    v=sine_difference(j);return cm_mul(cm_mul(v,v),sine_difference(2*j))
num=reduce_cyclotomic(triple_sine(5));arith=[]
for j in range(1,5):
    den=reduce_cyclotomic(triple_sine(j));assert any(den)
    arith.append(dict(MT_polarization_equation_exponents=[int(k in (j,11-j))-int(k in (5,6))for k in range(1,11)],Gamma_value_numerator=num,Gamma_value_denominator=den,exact_field='Q(zeta11)',branch='positive real reflection identity',twist_monodromy_field_not_identified=True))
# The actual integral cocycle class sigma(A)=1 cannot be centered integrally.
mean_chi=Q(0);mean_sigma=Q(1,2);center_scalar=mean_sigma/(1-mean_chi)
assert 1+(-2)*center_scalar==0 and center_scalar.denominator==2
# Stability on the new genus-ten separating-node family.
stable_degrees=[(a,-a)for a in range(-20,21)if Q(a)>-Q(1,6)and Q(-a)>-Q(5,6)]
assert stable_degrees==[(0,0)]
out=dict(schema='Theory369GeometryExactNewReceiverChecks-v2',status='PASS',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 frozen_source_selection=pin(P/'selected-source-before-construction-v1.json'),
 proof_pins=[pin(P/'nielsen-square-spin-and-integral-fibre-proof-v1.md'),pin(P/'nielsen-square-spin-and-integral-fibre-proof-v2.md'),pin(P/'primitive-CM11-divisor-support-proof-v1.md'),pin(P/'primitive-separating-gluing-proof-v1.md'),pin(P/'CM11-circle-orbit-and-arithmetic-Gamma-source-v1.md')],
 followup_source=pin(P/'CM11-followup-exact-source-v1.json'),CM11_circle_orbit=dict(integer_matrix=[[int(x)for x in r]for r in M],rank=rank,reduced_matrix=[[str(x)for x in r]for r in w],all_power_Hodge_group_identification_claimed=False),arithmetic_Gamma=arith,integral_centering_hostile=dict(mean_chi=str(mean_chi),mean_sigma=str(mean_sigma),needed_scalar=str(center_scalar),nonzero_integral_class_mod2=1,integral_gauge_exists=False),primitive_separating_gluing=dict(genus=10,Jacobian_dimension=10,stable_multidegree=stable_degrees,source_genus2_rank_theorem_applied=False),
 exact_cotangent_sign=dict(actual_symplectic_matrix=W,inversion_matrix=I,involution=True,antisymplectic=True,wrong_cotangent_sign_rejected=True),
 theta_normalization=dict(nonzero_two_torsion_marks=[[str(x)for x in m]for m in marks],divisor_cocycle_triples_checked=27,nielsen_powers=nielsen_powers,actual_section_equality=False,spin_choice_torsor_retained=True),
 genuine_lattice_lifts=dict(bounded_group_law_controls=group_checks,F_homology=F_H1,G_homology=G_H1,F_H2_PD_basis_pullback=F_inv,G_H2_PD_basis_pullback=G_inv,nonzero_two_torsion_difference=True,not_asserted_equal_to_holomorphic_theta_normalization=True),
 CM11=dict(type_actions=type_actions,primitive_type_stabilizer=stabilizer,degree=10,genus=5,fourier_controls=fourier,nonzero_four_slot_supports=190,exact_zero_supports=9810,whole_support_table=supports,actual_surface_maps=4,actual_Poincare_kernel_divisors=4,target_dimension=20,cycle_codimension=2,pair_supported_only=True),
 log_CY_Fano_hostiles=fano_samples,Gysin_degree_controls=gysin,
 Maslov=dict(relative_pi2_rank=1,index_on_generator=4,fibre_area='1/(pi*h)',area_over_Maslov='1/(4*pi*h)',Maslov_two_class_exists=False,source_Floer_foundations_retained=True),
 mathematical_proof_boundary='Finite controls accompany the separate universal written proofs; no analytic/geometric theorem is kernel verified by this script.',automatic_promotions=0,Source_owners_opened=0,new_native_ports=0,full_parents_closed=False)
(P/'exact-new-receiver-checks-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['CM11','theta_normalization']},indent=2))
