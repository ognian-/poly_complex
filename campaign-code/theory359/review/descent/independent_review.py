"""Independent Sage field reconstruction and Smith-completed kernel bases."""
from pathlib import Path
from copy import deepcopy
from unittest.mock import patch
import builtins, hashlib, json
from sage.all import GF, matrix, vector, ZZ, QQ, identity_matrix, zero_matrix
from theory359_hermitian_descent import hermitian_galois_norm

D=Path(__file__).resolve().parent
C=D.parent.parent/'corpus'
PRODUCER=D.parent.parent/'descent'
x=json.loads((C/'hermitian-fourfold.json').read_text())
c=json.loads((C/'hermitian-all-plane-coordinates.json').read_text())
r=json.loads((PRODUCER/'exact-receipt.json').read_text())
F=GF(4,name='b');elts=[F(0),F(1),F.gen(),F.gen()+1]
planes=[matrix(F,[[elts[a] for a in row] for row in frame]) for frame in x['literal_planes']]
basis=[planes[i] for i in x['chosen_gram_indices']]
conjugates=[B.apply_map(lambda a:a**2) for B in basis]
def ip(B,C):
    return ZZ((1-(-2)**(6-B.stack(C).rank()))//3)
G=matrix(ZZ,[[ip(B,C) for C in basis] for B in basis])
H=matrix(ZZ,[[ip(B,C) for C in conjugates] for B in basis])
Aq=G.change_ring(QQ).inverse()*H
assert all(a.denominator()==1 for a in Aq.list())
A=matrix(ZZ,Aq);I=identity_matrix(ZZ,23)
assert A==matrix(ZZ,r['integral_operator_columns_are_conjugate_chosen_classes'])
assert A*A==I and A.transpose()*G*A==G
assert vector(ZZ,[1]*23)*A==vector(ZZ,[1]*23)
N,T=I+A,I-A

# Derive integer kernels through completed unimodular Smith bases rather
# than the producer's integer right_kernel(). The unused Smith columns
# give primitive saturated kernels and allow exact coordinate extraction.
def completed_kernel(B):
    diag,U,V=B.smith_form()
    assert U*B*V==diag
    assert abs(U.det())==abs(V.det())==1
    rank=B.rank()
    K=V.matrix_from_columns(range(rank,23))
    assert B*K==0
    inverse=matrix(ZZ,V.inverse())
    def extract(M):
        transform=inverse*M
        assert transform.matrix_from_rows(range(rank))==0
        return transform.matrix_from_rows(range(rank,23))
    return K,extract
P,pextract=completed_kernel(A-I)
Q,qextract=completed_kernel(A+I)
assert P.ncols()==12 and Q.ncols()==11
assert P.transpose()*G*Q==0
Pprod=matrix(ZZ,r['fixed_basis_columns']);Qprod=matrix(ZZ,r['anti_basis_columns'])
assert abs(pextract(Pprod).det())==1 and abs(qextract(Qprod).det())==1
assert abs(P.augment(Q).det())==2048
assert list(P.augment(Q).elementary_divisors())==[1]*12+[2]*11
assert (P.transpose()*G*P).det()==4096
assert (Q.transpose()*G*Q).det()==4096
norm=pextract(N);difference=qextract(T)
assert list(norm.elementary_divisors())==[1]*11+[2]
assert list(difference.elementary_divisors())==[1]*11
assert all(sum(N.column(j))==2 for j in range(23))
e0=vector(ZZ,[1]+[0]*22)
assert A*e0==e0 and sum(e0)==1
assert sum(sum(P.column(j))%2 for j in range(12))>0

lookup={tuple(B.list()):i for i,B in enumerate(planes)}
conj_ids=[lookup[tuple(B.apply_map(lambda a:a**2).list())] for B in planes]
assert conj_ids==r['all_891_plane_conjugate_indices']
fixed=[i for i,j in enumerate(conj_ids) if i==j]
orbits=[(i,j) for i,j in enumerate(conj_ids) if i<j]
assert len(fixed)==15 and len(orbits)==438
assert all(b==1 for row in c['coordinates'] for a,b in row)
coords=matrix(ZZ,[[ZZ(a) for a,b in row] for row in c['coordinates']]).transpose()
assert all(A*coords.column(j)==coords.column(conj_ids[j]) for j in range(891))
fixed_plane_coords=pextract(coords.matrix_from_columns(fixed))
assert list(fixed_plane_coords.elementary_divisors())==[1]*6+[0]*6
cycle_generators=coords.matrix_from_columns(fixed).augment(matrix(ZZ,[coords.column(i)+coords.column(j) for i,j in orbits]).transpose())
assert list(pextract(cycle_generators).elementary_divisors())==[1]*12

# Twenty-four actual cycle generators: one descended fixed plane and 23
# proper traces. A Smith-derived integer right inverse reconstructs every
# independently chosen primitive fixed basis column.
S=matrix(ZZ,23,1,list(e0)).augment(N)
Sp=pextract(S)
diag,U,V=Sp.smith_form()
assert U*Sp*V==diag
J=zero_matrix(ZZ,24,12)
for j in range(12):
    assert diag[j,j] in [1,-1]
    J[j,j]=diag[j,j]
K=V*J*U
assert Sp*K==identity_matrix(ZZ,12)
assert S*K==P
Kprod=matrix(ZZ,r['one_fixed_plane_and_23_basis_traces_generate_fixed']['explicit_coefficients_for_fixed_basis_columns'])
assert S*Kprod==Pprod

e1=vector(ZZ,[0,1]+[0]*21)
hn=vector(QQ,N*e1)/2
hd=vector(QQ,T*e1)/2
assert hn+hd==e1
assert hn[1]==hn[2]==QQ(1)/2
assert (G*hn)[10]==QQ(1)/2
assert (G*hd)[10]==QQ(1)/2
assert x['chosen_gram_indices'][10]==22

# Native ingress probes are against a fresh independently checked operator.
native={'schema':'ActualHermitianGaloisNormInput359','automatic_promotions':0,
        'field':'F2[a]/(a^2+a+1)','receiver':'sum Z_i^3=0 in P5 over F4',
        'coefficient_galois':'coefficient a->a^2',
        'planes':[x['literal_planes'][i] for i in x['chosen_gram_indices']],
        'class_coordinates':[2,-3,5]+[0]*20}
out=hermitian_galois_norm(native)
assert matrix(ZZ,out['coefficient_galois_operator'])==A
assert out['norm_class_coordinates']==list(N*vector(ZZ,native['class_coordinates']))
assert out['norm_class_degree']==2*sum(native['class_coordinates'])
assert out['all_invariant_classes_F2_realization_claimed'] is False
assert out['full_numerical_saturation_claimed'] is False
assert out['absolute_frobenius_multiplicity_claimed'] is False
assert out['characteristic_zero_hodge_comparison'] is False
assert out['native_benchmark_output'] is False
permutation_checks=[]
for permutation in [list(reversed(range(23))),list(range(7,23))+list(range(7)),[1,0]+list(range(2,23))]:
    R=matrix(ZZ,[[int(i==permutation[j]) for j in range(23)] for i in range(23)])
    p=deepcopy(native)
    p['planes']=[native['planes'][j] for j in permutation]
    p['class_coordinates']=list(map(int,R.transpose()*vector(ZZ,native['class_coordinates'])))
    o=hermitian_galois_norm(p)
    assert matrix(ZZ,o['coefficient_galois_operator'])==R.transpose()*A*R
    assert matrix(ZZ,o['integral_intersection_gram'])==R.transpose()*G*R
    assert o['retained_basis_planes']==p['planes']
    assert R*vector(ZZ,o['norm_class_coordinates'])==N*vector(ZZ,native['class_coordinates'])
    permutation_checks.append(permutation)

# Supplied row frames need not be RREF, and must remain marked literally.
p=deepcopy(native)
for frame in p['planes']:
    frame[0]=[a^b for a,b in zip(frame[0],frame[1])]
    frame[1],frame[2]=frame[2],frame[1]
framed=hermitian_galois_norm(p)
assert matrix(ZZ,framed['coefficient_galois_operator'])==A
assert framed['retained_basis_planes']==p['planes']

orig_open=builtins.open
def no_corpus_open(file,*args,**kwargs):
    name=str(file)
    if '/corpus/' in name or 'hermitian-fourfold.json' in name or 'hermitian-all-plane-coordinates.json' in name:
        raise AssertionError('Hidden corpus dependency '+name)
    return orig_open(file,*args,**kwargs)
with patch('builtins.open',no_corpus_open),patch.object(Path,'read_text',side_effect=AssertionError('Hidden Path read')),patch.object(Path,'read_bytes',side_effect=AssertionError('Hidden Path read')):
    hidden=hermitian_galois_norm(deepcopy(native))
assert hidden['coefficient_galois_operator']==out['coefficient_galois_operator']

rejections=[]
def reject(name,key,value):
    p=deepcopy(native);p[key]=value
    try:hermitian_galois_norm(p)
    except ValueError:rejections.append(name)
    else:raise AssertionError('Guard accepted '+name)
reject('bool promotions','automatic_promotions',False)
reject('absolute Frobenius substitution','coefficient_galois','absolute Frobenius')
reject('characteristic-zero field','field','Q')
reject('half-integral coordinate','class_coordinates',[QQ(1)/2]+[0]*22)
reject('rational-pair coordinate','class_coordinates',[[1,2]]+[0]*22)
reject('coordinate bool','class_coordinates',[False]+[0]*22)
reject('out-of-budget coordinate','class_coordinates',[10**6+1]+[0]*22)
dependent=deepcopy(native['planes']);dependent[1]=dependent[0]
reject('dependent actual plane basis','planes',dependent)
nonisotropic=deepcopy(native['planes']);nonisotropic[0]=[[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,0,0,0]]
reject('nonisotropic rank3 plane','planes',nonisotropic)

def rows(B):return [list(map(int,r)) for r in B.rows()]
receipt={
 'schema':'Theory359IndependentHermitianDescentReview-v1','automatic_promotions':0,
 'producer_exact_sha256':hashlib.sha256((PRODUCER/'exact-receipt.json').read_bytes()).hexdigest(),
 'native_module_sha256':hashlib.sha256((D.parents[3]/'apoly/theory359_hermitian_descent.py').read_bytes()).hexdigest(),
 'method':'SageGF4 conjugate-frame Gram reconstruction; primitive kernels from distinct unimodular Smith completions; independent integer right inverse',
 'independent_operator':rows(A),'independent_fixed_basis':rows(P),'independent_anti_basis':rows(Q),
 'operator_involution_and_isometry':True,'operator_trace':int(A.trace()),
 'fixed_rank':12,'anti_rank':11,'fixed_discriminant':4096,'anti_discriminant':4096,
 'fixed_anti_direct_glue_index':2048,'fixed_anti_direct_glue_smith':[1]*12+[2]*11,
 'norm_relative_smith':[1]*11+[2],'difference_relative_smith':[1]*11,
 'norm_image_exact_even_degree_fixed':True,'degree_odd_fixed_plane_census_index':0,
 'all891_conjugate_indices_match':True,'all891_coordinate_equivariance':True,
 'fixed_plane_count':15,'nontrivial_orbits':438,'fixed_plane_class_rank':6,
 'all_fixed_planes_plus_orbit_traces_fixed_index':1,
 'actual24cycle_generators':rows(S),'independent24x12_reconstruction':rows(K),
 'producer24x12_reconstruction_verified':True,
 'half_norm_pairing_actual_plane22':'1/2','half_difference_pairing_actual_plane22':'1/2',
 'every_integral_overlattice_half_projector_obstruction':True,
 'retained_basis_permutation_checks':permutation_checks,'nonRREF_marked_frames_preserved':True,
 'no_hidden_corpus_read_native_probe':True,'strict_rejections':rejections,
 'authority_flags_appropriate':True,
 'nonclaims':['fullChow descent','fullnumerical invariant saturation','characteristiczero Hodge','absolute Frobenius multiplicity','global prismatic map','canonical/functorial representative section']}
(D/'independent-receipt.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print('PASS independentA, Smithcompletedkernels, relativeimages,24cycle reconstructions, all891 equivariance, halfpairing,3 reorders, nonRREF, hiddenread guard,9 hostileguards')
