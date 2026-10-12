from fractions import Fraction as Q
import json

def mul(a,b):
 return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def sub(a,b):return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def det2(m):return m[0][0]*m[1][1]-m[0][1]*m[1][0]
def show(m):return [[str(x) for x in row] for row in m]

I=[[Q(1),Q(0)],[Q(0),Q(1)]]
P=[[Q(1),Q(0)],[Q(0),Q(0)]]
z=[[Q(0)],[Q(1)]]
assert mul(I,P)==mul(P,I)
assert mul(P,z)!=z
assert mul([[Q(0),Q(1)]],z)==[[Q(1)]]
hodge={'client':'classical-hodge','receiver':'finite dimensional rational vector spaces with declared surrogate cycle map P=diag(1,0)','positive_target_norm_squared':'1','compatible_identity_square':True,'target_in_image':False,'image_certificate':'Every P(x,y)=(x,0), whereas target=(0,1).','authority':'exact computational and elementary linear argument','native_Hodge_realization':False,'hard_discharge':False}

A=I;B=[[Q(1),Q(1,2)],[Q(1,2),Q(1)]]
assert [A[i][i] for i in range(2)]==[B[i][i] for i in range(2)]
assert A[0][0]>0 and B[0][0]>0 and det2(A)>0 and det2(B)>0 and A!=B
# f(t)=t and g(t)=t+t^4 agree through jet order 3 at zero.
f=[0,1,0,0,0];g=[0,1,0,0,1]
assert f[:4]==g[:4] and sum(f)!=sum(g)
kahler={'client':'categorical-kahler','receiver':'rational symmetric matrices and Q[t] at t=0','A':show(A),'B':show(B),'leading_principal_minors_A':['1',str(det2(A))],'leading_principal_minors_B':['1',str(det2(B))],'diagonal_equal':True,'off_diagonal_equal':False,'jet_order':3,'equal_jets':True,'f_at_one':sum(f),'g_at_one':sum(g),'authority':'exact rational computation; positivity via completing squares or the two by two principal-minor criterion','native_categorical_realization':False,'hard_discharge':False}

S=[[Q(0),Q(1)],[Q(1),Q(0)]];T=I;F=I;zero=[[Q(0),Q(0)],[Q(0),Q(0)]]
assert mul(S,S)==I and mul(T,T)==I
assert mul(F,zero)==mul(zero,F)
defect=sub(mul(F,S),mul(T,F))
assert defect!=zero
lie={'client':'discrete-lie','receiver':'degree-zero Q[C2] representations','source_action':show(S),'target_action':show(T),'map':show(F),'chain_defect':show(zero),'equivariance_defect_Fs_minus_tF':show(defect),'chain_map':True,'equivariant':False,'authority':'exact rational matrix computation','native_building_or_lattice_realization':False,'hard_discharge':False}

# Finite samples support, but do not prove, the universal inverse-limit argument.
rows=[]
for n in range(1,13):
 modulus=2**n
 assert (2**n)%modulus==0
 assert 1%modulus!=0
 if n>1:assert (1%modulus)%(2**(n-1))==1
 rows.append({'stage_n':n,'modulus':modulus,'unit':1,'annihilator_2_power_n_mod_stage':0})
nonannihilation=[]
for k in range(13):
 n=k+1;v=(2**k)%(2**n);assert v!=0
 nonannihilation.append({'localizing_exponent_k':k,'witness_stage_n':n,'2_power_k_times_unit_mod_stage':v})
cond={'client':'condensed-perfectoid','receiver':'ordinary Z-modules, tower Z/2^n, localization S={2^k}','finite_stage_controls':rows,'nonannihilation_controls':nonannihilation,'finite_stage_localized_module_zero_reason':'2^n annihilates Z/2^n and belongs to S.','universal_nonannihilation_argument':'For every k>=0, the coordinate of 2^k times the compatible unit at stage k+1 is 2^k modulo 2^(k+1), hence nonzero. Thus no element of S annihilates the compatible unit.','exchange_isomorphism':False,'authority':'finite exact modular computations plus separate elementary all-k derivation','solid_or_perfectoid_receiver':False,'hard_discharge':False}
print(json.dumps({'schema':'Theory393ExactControls-v1','all_assertions_passed':True,'controls':[hodge,kahler,lie,cond],'automatic_promotions':0,'benchmark_hard_gates_discharged':0},indent=2,sort_keys=True))
