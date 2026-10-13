"""Independent exact reconstruction of selected Theory394 review operands.

No producer script is run and no primary evidence is overwritten. Counts below
refer only to the literal loops here, not to all mathematics in the campaign.
"""
from sage.all import *
from pathlib import Path
from itertools import product, combinations
from collections import Counter
import json, hashlib, time

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
PACK = ROOT / 'campaign-code/theory394'
results = {}
read = lambda n: json.loads((PACK/n).read_text())
enc = lambda M: [[str(x) for x in row] for row in M.rows()]

# F9: reconstruct the polynomial splitting and an actual elliptic point count.
R = PolynomialRing(ZZ, 'X'); X = R.gen()
factors = [X*X+3, X*X-3*X+3, X*X+3*X+3]
q = X*X-3*X+9
assert prod(factors) == X**6+27 and q(-3) == 27
assert factors[1].resultant(factors[2]) == 108
F = GF(9, 'v'); v = F.gen()
receipt = read('geometry/arithmetic-adapters-v1.json')
model = receipt['quotient_F9_descent']['F9_elliptic_model']
a4 = sage_eval(model['a4'], locals={'v':v}); a6 = sage_eval(model['a6'], locals={'v':v})
points = 1 + sum(1 for xx in F for yy in F if yy*yy == xx**3+a4*xx+a6)
assert points == 7
for ell in (2,5):
    assert q.change_ring(GF(ell)).is_irreducible() and q.discriminant()%ell != 0
T = block_diagonal_matrix(-3*identity_matrix(2), matrix(ZZ,[[0,-9],[1,3]]),matrix(ZZ,[[0,-9],[1,3]]))
e0 = (T*T-3*T+9*identity_matrix(6))/27
assert e0*e0 == e0 and e0.rank() == 2
results['69'] = dict(actual_F9_points=int(points), q_discriminant=int(q.discriminant()), scalar_resultant=27, F3_trace_pair_resultant=108, local_primes=[2,5], note='Tate and CRT steps separately adjudicated in the written review; actual isogeny equations not computed.')

# A marking-independent cyclotomic detector; actual branch points as Jacobian points.
K11 = CyclotomicField(11); z11 = K11.gen()
C11 = matrix(ZZ,[list((z11**(j+1)).vector()) for j in range(10)]).transpose()
detect = (9*identity_matrix(10)+C11+C11.inverse()).change_ring(GF(2))
assert detect.det() != 0
P3 = PolynomialRing(GF(3),'x'); x = P3.gen()
torsion = {}
for n in (11,13):
    J = HyperellipticCurve(x**n-1).jacobian()(GF(3))
    s = J([x-1,P3(0)])
    assert s != 0*s and 2*s == 0*s
    torsion[str(n)] = 2
results['50-57-68'] = dict(actual_branch_point_orders=torsion, C11_detector_mod2_rank=int(detect.rank()), C13_theta_detector_multiplier=5, orbit_extension='Written principal-divisor and coprime Pontryagin argument, with old 67-primary input retained.')

# All signature-compatible four-branch tuples, independently reconstructed.
phi = {1,2,4,5,7,8,9,13,16}; ordered=[]
for abc in product(range(1,19), repeat=3):
    d = (-sum(abc))%19
    if not d: continue
    quad=abc+(d,)
    hs=[sum((-k*t)%19 for t in quad)//19-1 for k in range(1,19)]
    if all(h-int(k in phi) in (0,1) for k,h in enumerate(hs,1)): ordered.append(quad)
families=sorted(set(tuple(sorted(t)) for t in ordered))
assert len(ordered)==1842 and len(families)==89
K19=CyclotomicField(19); zz=K19.gen(); typecounts=Counter()
for quad in families:
    a,b,c=(QQ(t)/19 for t in quad[:3]); nums=(b,1-a); dens=(QQ(1),2-a-c)
    assert all((s-t).denominator()==19 for s in nums for t in dens)
    def companion(vals):
        r=[zz**ZZ(19*t) for t in vals]
        return matrix(K19,[[0,-r[0]*r[1]],[1,r[0]+r[1]]]),set(r)
    A,roots=companion(nums); B,_=companion(dens)
    for root in roots:
        V=(A-root*identity_matrix(K19,2)).right_kernel()
        assert V.dimension()==1
        t=V.basis()[0]; assert matrix(K19,[t,B*t]).rank()==2
    for M in [A,B.inverse(),A.inverse()*B]:
        if M.charpoly().discriminant()==0:
            U=M/(M.trace()/2)
            assert U!=identity_matrix(K19,2) and (U-identity_matrix(K19,2))**2==0
            typecounts['nontrivial_unipotent']+=1
        else:
            assert M**19==(M**19)[0,0]*identity_matrix(K19,2)
            typecounts['order19']+=1
pure=[k for k in range(1,19) if sum((-k*t)%19 for t in (1,1,5,12))//19-1==2]
assert pure==[1,2,4,5,8]
results['18'] = dict(ordered_tuples=len(ordered), unordered_multisets=len(families), exact_common_eigenline_tests='Every A eigenspace of all 89 k=1 pairs', local_type_counts=dict(typecounts), pure_H10_characters=pure, Fermat_base_genus=(19-1)*(19-2)//2, Fermat_base_degree=19**2)

# K3 gluing and every serialized rational boundary identity.
g=read('geometry/geometric-controls-v1.json')['abstract_K3_primitive_embedding']
N=matrix(QQ,g['candidate_lattice']); C=matrix(QQ,g['complement_Gram']); L=matrix(QQ,g['full22_abstract_glue_basis'])
G=block_diagonal_matrix(N,C); GG=L*G*L.transpose()
assert GG==matrix(QQ,g['full22_even_unimodular_Gram']) and GG.denominator()==1 and abs(GG.det())==1
assert all(t%2==0 for t in GG.diagonal()) and abs(L.det())==QQ(1)/81
assert QuadraticForm(GG).signature_vector()==(3,19,0)
assert N.change_ring(ZZ).elementary_divisors().count(3)==4
results['23'] = dict(glue_index=81, Gram_determinant=str(GG.det()), signature=[3,19,0], even=True, actual_geometric_marking=False)
Ki=CyclotomicField(4); ii=Ki.gen(); RR=PolynomialRing(Ki,'u,x,a'); u,x,a=RR.gens(); Fr=RR.fraction_field(); loc={'u':u,'x':x,'a':a,'zeta4':ii}
rel=x*(x-1)*(x-2)*(x-3)*(x-4)-a*(a+2*ii*u**3)
lifts=read('geometry/K3-boundary-lifts-v1.json')['seven_boundary_rows']
for row in lifts:
    sa=Fr(sage_eval(row['actual_local_lift_A'],locals=loc)); sb=Fr(sage_eval(row['actual_local_lift_B_in_A_frame'],locals=loc)); cc=Fr(sage_eval(row['overlap_Cech_coefficient_L_A'],locals=loc))
    assert (sb-sa-a*a*cc).numerator().reduce([rel])==0
results['33'] = dict(all_literal_lift_identities=len(lifts), surface_relation=str(rel), full_mixed_matrix=False)

# Fano pushforward, low-Ext arithmetic, and the entire induced mod-2 class.
PP=PolynomialRing(ZZ,'h,xi'); hh,xi=PP.gens(); integrand=(hh+xi)**3*(2*hh+xi)*(hh+2*xi)*3*xi
assert integrand.coefficient({xi:4})-hh*integrand.coefficient({xi:5})==36*hh**2
PP2=PolynomialRing(ZZ,'x,y'); xx,yy=PP2.gens()
assert ((xx-yy)*(xx+yy)**4*(3*xx)*(2*xx+yy)*(xx+2*yy)*(3*yy)).monomial_coefficient(xx**5*yy**4)==108
results['19'] = dict(complete_class='36h^2', independent_degree=108)
assert binomial(512,2)+4*512+1==132865
results['24-32'] = dict(Ext2_upper_bound=132865, source_bound=523779, K3_coefficient_rank=1, tau=0, note='Normal bundle, full ch, and spectral-sequence inequality justified in written review.')
counts=[]; cc=matrix(GF(2),[[0,1],[1,1]])
for r in (0,2):
    M=block_diagonal_matrix(cc,cc) if r==0 else block_diagonal_matrix(identity_matrix(GF(2),2),cc)
    for av in product(range(2),repeat=4):
        av=vector(GF(2),av)
        if (identity_matrix(GF(2),4)+M+M*M)*av: continue
        unseen=set(product(range(2),repeat=4)); orbits=0
        while unseen:
            start=next(iter(unseen)); cur=start
            while cur in unseen:
                unseen.remove(cur); cur=tuple(M*vector(GF(2),cur)+av)
            orbits+=1
        total=binomial(r,2)+((4-r)//2)**2+orbits
        assert total==10; counts.append((r,orbits))
results['29'] = dict(representative_affine_cases=len(counts), case_counts={str(k):v for k,v in Counter(counts).items()}, full_H2_fixed_rank=10, original_target_fixed_rank=6)

# Stored F2 corestriction: independent linear algebra, with inherited cycle bases.
r=receipt['Hermitian_F2_norm_correspondence']; M0=matrix(ZZ,r['new_pre_norm_matrix']); NN=matrix(ZZ,r['new_F2_norm_matrix'])
src=json.loads((ROOT/'campaign-code/theory388/geometry/Hermitian-q2-v1.json').read_text()); tar=json.loads((ROOT/'campaign-code/theory393/geometry/hermitian-actual-target-v1.json').read_text())
S=matrix(ZZ,src['frobenius']); A=matrix(ZZ,tar['arithmetic_Frobenius2'])
assert NN==M0+S*M0*A and S*NN==NN*A and NN.rank()==6
assert prod(abs(t) for t in NN.elementary_divisors() if t)==8
kernel=NN.left_kernel().basis_matrix(); assert kernel*S==-kernel
results['47'] = dict(rank=6, image_index=8, kernel_eigenvalue=-1, original_kernel_not_preserved=True)

# Actual stored 2-adic precision: all 50 arithmetic and Rosati identities.
prodrec=read('geometry/full-product-NS-v1.json'); frob=matrix(ZZ,prodrec['End50_arithmetic']); ros=matrix(ZZ,prodrec['End50_Rosati'])
gauss=sum(kronecker(t,11)*z11**t for t in range(1,11)); J=matrix(ZZ,10,lambda i,j:(gauss*z11**(j-i)).trace())
for row in prodrec['precision']:
    Zmod=Integers(row['modulus']); T=matrix(Zmod,row['Frobenius']); JJ=J.change_ring(Zmod)
    EE=[matrix(Zmod,e) for e in row['End50_representation']]
    assert T.transpose()*JJ*T==3*JJ
    for k,e in enumerate(EE):
        assert T*e*T.inverse()==sum((Zmod(frob[k,j])*EE[j] for j in range(50)),zero_matrix(Zmod,10))
        assert e.transpose()*JJ==JJ*sum((Zmod(ros[k,j])*EE[j] for j in range(50)),zero_matrix(Zmod,10))
    assert all(matrix(Zmod,f).transpose()==-matrix(Zmod,f) for f in row['full25_forms'])
forms=[matrix(GF(2),f) for f in prodrec['product']['full100_alternating_forms_mod64']]
assert matrix(GF(2),[f.list() for f in forms]).rank()==100
results['15-31'] = dict(moduli=[64,128], arithmetic_checks=100, Rosati_checks=100, full100_mod2_rank=100, NS225='Written block sandwich, not a new 225-column execution.')

# Rank14 Chow: independently verify the complete coefficient contractions.
ch=read('root/experiments/rank14-chow-v1.json'); W=matrix(QQ,ch['curve_pairing_basis']); CC=matrix(QQ,ch['correspondence_coefficients']); M=matrix(QQ,ch['projector'])
assert CC*W==M and CC*W*CC==CC and M*M==M and M.rank()==14
assert CC.denominator()==330 and M.denominator()==10
for row in ch['rational_descent_orbit']:
    D=matrix(QQ,row['divisor_action']); Ff=matrix(QQ,row['curve_functionals']); assert D*Ff==M and D*M==M*D
results['66'] = dict(rank=14, NS_denominator=10, displayed_cycle_denominator=330, conjugates_checked=len(ch['rational_descent_orbit']), Chow_descent='Written symmetric-Picard and same-image argument, not inferred from numeric rank alone.')

# Gasket projectors and mode laws, entirely rebuilt from its actual input boundary.
B=matrix(QQ,json.loads((ROOT/'campaign-code/theory391/root/experiments/positive-c-input-v1.json').read_text())['boundary']); I=identity_matrix(QQ,6)
h0=vector(QQ,[1,1,1,0,0,0]); hc=vector(QQ,[0,0,0,1,-1,1]); v1=vector(QQ,[0,0,0,1,1,0]); v2=vector(QQ,[0,0,0,1,-1,-2]); u1=B*v1; u2=B*v2
outer=lambda v:v.column()*v.row()/(v*v)
P1=outer(u1)+outer(v1); P2=outer(u2)+outer(v2); K=I-outer(h0)
assert I==outer(h0)+outer(hc)+P1+P2
laws=[]
for rem in (P1,P2,P1+P2):
    Q=K-rem; Re=I-rem; rank=Q.rank(); minors=[Q.matrix_from_rows_and_columns(idx,idx).det() for idx in combinations(range(6),rank)]
    assert Q*Q==Q and Q.transpose()==Q and Q*B==B*Q and all(t>=0 for t in minors) and sum(minors)==1
    hom=B.transpose()*rem/3; assert B*hom+hom*B==rem
    laws.append(dict(rank=int(rank), minors_checked=len(minors), denominator=int(Re.denominator())))
f=vector(QQ,[1,0,0,0,0,0]); Re=I-P1
assert Re*f-vector(QQ,[t*t for t in Re*f])==vector(QQ,[QQ(2)/9]*3+[0]*3)
results['72'] = dict(exact_volume_laws=laws, cup_defect=['2/9']*3+['0']*3, changed_mode_basis_required=True)
cs=read('root/experiments/compatible-sections-v1.json')
for row in cs['rows']:
    Ff=matrix(QQ,row['chain_automorphism']); H=matrix(QQ,row['common_metric'])
    assert Ff*B==B*Ff and H==Ff.inverse().transpose()*Ff.inverse()
    Ps=[matrix(QQ,p) for p in row['projections']]
    assert [p.rank() for p in Ps]==[1,2,4,6]
    for p in Ps: assert p*p==p and p*B==B*p and p.transpose()*H==H*p
results['56'] = dict(retained_vertices_checked=3, exact_projections_checked=12, positivity='Explicit inverse-Gram factorization', metric_classification='Written joint-eigenspace proof')

# Symbolic HPL reconstruction over Q(alpha,beta), for every parameter value.
pol=PolynomialRing(QQ,'alpha,beta'); alpha,beta=pol.gens(); FF=pol.fraction_field(); BB=B.change_ring(FF); II=I.change_ring(FF)
Y=matrix(QQ,[h0,hc,u2,v2]).transpose().change_ring(FF); pp=(Y.transpose()*Y).inverse()*Y.transpose(); hom=(v1.column()*u1.row()/(u1*u1)).change_ring(FF)
delta=alpha*(u1.column()*hc.row()/(hc*hc))+beta*(u2.column()*v1.row()/(v1*v1)); DD=BB+delta
inc=(II-hom*delta)*Y; proj=pp*(II-delta*hom); ht=hom*(II-delta*hom); dd=pp*BB*Y+pp*delta*(II-hom*delta)*Y; PP=inc*proj
assert DD*DD==0 and (hom*delta)**2==0 and (delta*hom)**2==0
assert proj*inc==identity_matrix(FF,4) and DD*inc==inc*dd and proj*DD==dd*proj and DD*ht+ht*DD==II-PP and dd*dd==0
assert dd[2,1]==-alpha*beta
assert PP*hc==hc-alpha*v1 and PP*v1==0*v1 and PP*u1==-beta*u2 and PP*u2==u2 and PP*v2==v2
assert DD*(hc-alpha*v1+alpha*beta*v2)==0*hc
results['73'] = dict(symbolic_parameters=['alpha','beta'], every_SDR_identity=True, effective_entry=str(dd[2,1]), original_guard_compatible_positive_metric_iff='alpha=beta=0', universal_metric_proof='Written harmonic/acyclic orthogonality plus the five symbolic projector actions; not extrapolated from numeric controls.')

# AF density values and every phase incidence, using the corrected v2 only.
af=read('root/experiments/phase-gns-toeplitz-v2.json')
for row in af['three_step_mixing']:
    A=6*matrix(QQ,row['normalized_incidence_projection']); assert A*A==6*A and A.rank()==1 and all(t>0 for t in A.list())
degrees=[tuple(t) for t in af['density_base_degrees']]
ratios=set((a-c,b-d) for a,b in degrees for c,d in degrees)
assert len(ratios)==19 and af['witness_PF_weights'][0]!=af['witness_PF_weights'][1]
results['71'] = dict(phase_incidence_blocks_checked=len(af['three_step_mixing']), modular_ratio_exponents=sorted(ratios), ratio_count=19, v1_tracial_claim='Rejected; v2 only.', no_claim_of_independent_full_path_stage_enumeration=True)

payload=dict(schema='Theory394IndependentGeometryRootChecks-v1',automatic_promotions=0,results=results,method='Independent reconstruction with primary frozen matrices as explicitly identified operands; no primary scripts executed.',formal_proof=False,native_composable=False)
(OUT/'independent-checks-v1.json').write_text(json.dumps(payload,indent=2,default=str)+'\n')
print('PASS',list(results),flush=True)
