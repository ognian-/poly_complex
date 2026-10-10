"""Exact CM15 full symplectic transport and finite Schwartz presentations.

This is an arithmetic/Schwartz construction, not a theta nonvanishing theorem.
All Weil lift scalars and the actual SU(V) smooth-action import are retained.
"""
import gzip, hashlib, json, pathlib
from sage.all import *
P=pathlib.Path(__file__).parent
def pin(p):
    p=pathlib.Path(p);b=p.read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(M):return [[str(x)for x in r]for r in M]
def den(M):return ZZ(lcm(x.denominator()for x in M.list()))
R=PolynomialRing(QQ,'T');T=R.gen();F=NumberField(T**4-T**3-4*T**2+4*T+1,'t');t=F.gen()
E=CyclotomicField(15,'z');z=E.gen();em=F.hom([z+z**-1],E);bar=E.hom([z**-1],E);delta=z-z**-1;D=4-t*t
A=t+1;B=2*t-1;C=2*t-3;x=t**3-t*t-4*t+3;u=t*t-6;v=3*t**3-11*t+1
Hs=diagonal_matrix(F,[-A*B*C,-A*B]);Hts=[diagonal_matrix(F,[-B*C,-B]),diagonal_matrix(F,[-1,-C])]
Ms=[matrix(E,[[em(x),delta],[em(C)*delta,em(x)]]),matrix(E,[[-em(C*v),em(u)],[em(u),em(v)]])]
embedding=matrix(QQ,8,4,lambda i,j:(em(t**j)).list()[i])
def unembed(a):
    co=embedding.solve_right(vector(QQ,a.list()));f=F(list(co));assert em(f)==a;return f
def rep(a):return matrix(QQ,4,4,lambda i,j:(a*t**j).list()[i])
trace=matrix(ZZ,4,4,lambda i,j:ZZ((t**(i+j)).trace()))
assert abs(trace.det())==abs(F.discriminant())
TF=block_diagonal_matrix([trace]*6);TFI=TF.inverse();n=24
J=block_matrix(QQ,[[zero_matrix(QQ,n),identity_matrix(QQ,n)],[-identity_matrix(QQ,n),zero_matrix(QQ,n)]])
hv=[F(2),F(2),3-2*t]
def frep(M):
    return block_matrix(QQ,[[rep(a)for a in row]for row in M])
def symplectic_transport(M,Ht):
    real=M.apply_map(lambda a:unembed((a+bar(a))/2))
    imag=M.apply_map(lambda a:unembed((a-bar(a))/(2*delta)))
    AF=[];BF=[];CF=[];DF=[]
    for h in hv:
        Ks=h*Hs;Kt=h*Ht
        AF.append(Kt*real*Ks.inverse()); BF.append(-2*D*Kt*imag)
        CF.append(imag*Ks.inverse()/2); DF.append(real)
    aa=frep(block_diagonal_matrix(AF));bb=frep(block_diagonal_matrix(BF))
    cc=frep(block_diagonal_matrix(CF));dd=frep(block_diagonal_matrix(DF))
    # r=TrGram*p identifies Trace_F/Q(p.q'-q.p') with r.q'-q.r'.
    S=block_matrix(QQ,[[TF*aa*TFI,TF*bb],[cc*TFI,dd]])
    assert S.transpose()*J*S==J
    return S,real,imag

def OErep(M):
    return matrix(ZZ,16,16,lambda i,j:(M[i//8,j//8]*z**(j%8)).list()[i%8])
Lmaps=[OErep(M)for M in Ms]
for M,Ht,L in zip(Ms,Hts,Lmaps):
    HtE=matrix(E,2,2,[em(a)for a in Ht.list()]);HsE=matrix(E,2,2,[em(a)for a in Hs.list()])
    assert M.apply_map(bar).transpose()*HtE*M==HsE
    assert abs(L.det())==abs(M.det().norm())
common_den=lcm(den(L.inverse())for L in Lmaps)
# Sum of the three actual OE-modules in the same source rational multiplicity space.
cols=block_matrix(QQ,1,3,[identity_matrix(QQ,16)]+[L.inverse()for L in Lmaps])
common_basis=(common_den*cols).change_ring(ZZ).transpose().row_module().basis_matrix().transpose()/common_den
assert common_basis.nrows()==16 and common_basis.ncols()==16
assert all(a in ZZ for a in common_basis.inverse().list())
for L in Lmaps:assert all(a in ZZ for a in (common_basis.inverse()*L.inverse()).list())
common_index=ZZ(1/abs(common_basis.det()))
nest=Lmaps[1]*Lmaps[0].inverse()
assert all(a in ZZ for a in nest.list())
nest=nest.change_ring(ZZ);nest_smith=nest.smith_form()[0]
nested_nonunits=[int(abs(nest_smith[i,i]))for i in range(16)if abs(nest_smith[i,i])!=1]
assert nested_nonunits==[31,31]
assert common_index==abs(Lmaps[1].det())
moduli=[]
for L in Lmaps:
    snf=L.smith_form()[0];moduli.append([int(abs(snf[i,i]))for i in range(16)if abs(snf[i,i])!=1])

switches=[]
for no,(M,Ht,L)in enumerate(zip(Ms,Hts,Lmaps),1):
    S,real,imag=symplectic_transport(M,Ht)
    aa=S[:n,:n];bb=S[:n,n:];cc=S[n:,:n];dd=S[n:,n:]
    if cc.is_invertible():
        U=aa*cc.inverse();V=cc.inverse()*dd
        assert U==U.transpose()and V==V.transpose()
        I=identity_matrix(QQ,n);O=zero_matrix(QQ,n)
        def chirp(Q):return block_matrix(QQ,[[I,Q],[O,I]])
        linear=block_matrix(QQ,[[cc.inverse().transpose(),O],[O,cc]])
        fourier=block_matrix(QQ,[[O,-I],[I,O]])
        assert chirp(U)*linear*fourier*chirp(V)==S
        d=2*den(V)  # dV and d^2V/2 integral, hence chi_V is dZhat-periodic on Zhat.
        assert all(a in ZZ for a in(d*V).list())and all(a in ZZ for a in(d*d*V/2).list())
        support_den=d*den(cc)
        preliminary_period=d*den(cc.inverse())
        period=2*support_den*preliminary_period*den(U)
        assert all(a in ZZ for a in(period*cc.inverse()/d).list())
        assert all(a in ZZ for a in(period*U/support_den).list())
        assert all(a in ZZ for a in(period*period*U/2).list())
        recipe=dict(operator_order_right_to_left=['chirp(V)','finite-Fourier-w','normalized-linear(C)','chirp(U)'],
            C=rows(cc),U=rows(U),V=rows(V),chirp_digit_modulus=int(d),gauss_digit_count=str(d**n),
            exact_formula='phi_ad(y)=kappa*|det(C)|_f^(-1/2)*psi_f(y^T U y/2)*d^(-24)*1_{d^(-1)Zhat^24}(C^(-1)y)*sum_{r in (Z/dZ)^24}psi_f(r^T V r/2-r^T C^(-1)y)',
            psi_f='For rational a, psi_f(a)=exp(-2*pi*i*a); local standard Q_p character trivial on Z_p, and global F character is its Trace_F/Q pullback.',
            determinant_Q=str(cc.det()),lift_scalar='kappa is the product of the specified elementary paired finite metaplectic lifts; retained, not replaced by1. Opposite paired lift negates kappa and its infinite factor together.',
            formula_support_denominator=int(support_den),formula_translation_period=int(period),
            nonzero_input='Unitary invertible Fourier/chirp/linear operators send nonzero phi_ref to nonzero phi_ad; no theta image or period nonvanishing inferred.')
    else:
        assert not bb and not cc and aa==dd.inverse().transpose()
        support_den=den(dd);period=den(dd.inverse())
        recipe=dict(operator_order_right_to_left=['normalized-linear(D)'],D=rows(dd),
            exact_formula='phi_ad(y)=kappa*|det(D)|_f^(-1/2)*1_{Zhat^24}(D^(-1)y)',
            psi_f='Same standard Trace_F/Q additive character as first switch.',determinant_Q=str(dd.det()),
            lift_scalar='kappa is the retained paired linear-lift scalar; no unpaired normalization or rational-valuedness claim.',
            formula_support_denominator=int(support_den),formula_translation_period=int(period),
            nonzero_input='The linear operator is invertible; its theta image may still vanish.')
    # A common rectangular-coset lattice gives an actual finite tensor recipe.
    s=lcm(support_den,period)
    recipe['rectangular_presentation']=dict(s=int(s),support='s^(-1)Zhat^24',invariance='s Zhat^24',
        coefficient_rule='For a in (Z/s^2Z)^24, c_a=phi_ad(a/s). Then phi_ad=sum_a c_a 1_{a/s+sZhat^24}.',
        product_factor_split='Reorder the24 position coordinates by the two actual multiplicity lines (12 each). Every rectangular coset indicator is a product of two line indicators.',
        total_cosets=str(s**(2*n)),enumeration_claimed=False,coefficients_defined_by_exact_formula=True)
    switches.append(dict(switch=no,multiplicity_matrix=rows(M),integral_multiplicity_smith_nonunits=moduli[no-1],
        multiplicity_index=int(abs(L.det())),inverse_denominator=int(den(L.inverse())),
        full_symplectic_rational_rank=48,position_rational_rank=24,transport_matrix=rows(S),matrix_denominator=int(den(S)),
        is_symplectic=True,position_momentum_mixing=bool(bb or cc),finite_Schwartz=recipe,
        finite_bad_prime_support=[int(p)for p in sorted(set(ZZ(den(S)).prime_divisors()+ZZ(recipe['formula_translation_period']).prime_divisors()))],
        actual_surface_rational_H1_maps=False,nonzero_ordered_surface_period=False))
sigrows=[]
for emb in sorted(F.embeddings(AA),key=lambda e:e(t)):
    signs=[int(sign(emb(a)))for a in Hs.diagonal()];vsign=[int(sign(emb(a)))for a in hv]
    targets=[[int(sign(emb(a)))for a in H.diagonal()]for H in Hts]
    assert all(sorted(ts)==sorted(signs)for ts in targets)
    sigrows.append(dict(real_t_interval=str(RIF(emb(t))),source_multiplicity_signs=signs,target_multiplicity_signs=targets,
        actual_V_signs=vsign,multiplicity_signature=[signs.count(1),signs.count(-1)],actual_V_signature=[vsign.count(1),vsign.count(-1)]))
assert [r['multiplicity_signature']for r in sigrows]==[[1,1],[1,1],[1,1],[0,2]]
assert [r['actual_V_signature']for r in sigrows]==[[3,0],[3,0],[3,0],[2,1]]
out=dict(schema='Theory374CM15ExactFiniteArithmeticAndSchwartz-v1',status='PASS-EXACT-ARITHMETIC-WITH-SOURCE-WEIL-IMPORT',
    before_constructor=pin(P/'before-constructor-seal-v1.json'),necessary_isometry_input=pin('campaign-code/theory373/geometry/CM15-explicit-both-switch-isometries-v1.json'),
    actual_surface_input=pin('campaign-code/theory372/geometry/CM15-principal3-surface-and-both-switch-inputs-v1.json'),
    primary_source=pin('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/04-theta.tex'),
    source_spans=[[58,101],[106,124],[284,306],[518,536],[540,596],[674,690],[789,793],[860,870]],
    coordinate_convention='E=F+delta F; vector a+delta b, q=a,p=-2(4-t^2)hV_i*hW_j*b; r=TraceGram*p. Ordered symplectic coordinates(r,q) have standard rational J. Each switch maps source coordinates to its target adapted coordinates; source remark518 uses inverse matrix for adapted-to-reference.',
    F_trace_Gram=rows(trace),F_trace_discriminant=int(trace.det()),F_integral_power_basis=True,
    actual_V_form='diag(2,2,3-2t); rank3 over E, signature(2,1) only at t in(3/2,2), positive definite at other real places.',
    exact_archimedean_signature_checks=sigrows,
    rank_extension_hostile='At all three nonactive places the actual rank2 switch plane is indefinite(1,1). No rank3 Hermitian form restricting to that plane can be positive definite there, for any added line or cross terms. Therefore M_i directsum1 is not an isometry of a source-compatible SU(V) carrier; even a varying third coefficient cannot repair the inherited indefinite restriction.',
    multiplicity_common_superlattice=dict(basis=rows(common_basis),definition='Lplus=OE^2+M1^(-1)OE^2+M2^(-1)OE^2 in the same rational source W.',
        index_over_OE2=int(common_index),basis_denominator=int(den(common_basis)),common_denominator=int(common_den),
        actual_nesting='OE^2 subset L1=M1^(-1)OE^2 subset L2=M2^(-1)OE^2; Lplus=L2.',
        L2_over_L1_smith_nonunits=nested_nonunits,nesting_certificate=rows(nest),L2_over_L1_index=int(abs(nest.det())),
        full_tensor_lattice='LambdaV tensor_OE Lplus, rank48 overZ',full_tensor_index_over_standard=str(common_index**3),
        source_group_action='SU(V) acts on V and commutes with both multiplicity matrices; its OE-integral lattice group preserves this full tensor lattice.',
        common_linear_level='The existing principal3 subgroup on OE^3 preserves all tensor lattices. This is an arithmetic substitution statement, not a Weil-input stabilizer calculation.'),
    reference_finite_input='phi_ref=1_{Zhat^24} in the explicit rational Schr reference coordinates.',switches=switches,
    common_actual_Weil_level=dict(status='EXISTS-BY-PINNED-SOURCE-SMOOTH-UNITARY-ACTION',
        precise_import='Lemma theta-unitary-splitting, lines540–596 and674–690: fixed additive character, unitary splitting restricted to actual G=SU(V), finite list of explicitly constructed Schwartz inputs.',
        conclusion='An open common Weil stabilizer intersects the OE^3 lattice stabilizer; some principal matrix Gamma(3N) lies in it and all the inputs descend to the same compact deeper cover.',
        numerical_N_constructed=False,missing_input='Explicit local unitary splitting phases/conductors at the finite bad primes; rectangular-coset invariance under translations alone does not certify the full Weil stabilizer.',
        no_congruence_subgroup_property_claim=True),
    hostile_controls=['First switch is not inverse linear substitution: off-diagonal position/momentum blocks are nonzero.',
        'Multiplicity Hermitian rank2 forms are not the rank3 surface form SU(2,1).',
        'Integral entries do not make either multiplicity matrix unimodular: quotient indices25/24025.',
        'Finite Schwartz nonzero does not imply a theta form or ordered period is nonzero.',
        'A principal cover does not supply rational H1 maps into prescribed CM factors.'],
    exceptional_twelve_cycles_supplied=False,index5_cycle_gluer_supplied=False,cubic329_cycle_supplied=False,prescribed_KS_tensor_supplied=False,
    nativeports=0,automatic_promotions=0)
raw=json.dumps(out,ensure_ascii=False,separators=(',',':')).encode();(P/'CM15-common-arithmetic-Schwartz-v1.json.gz').write_bytes(gzip.compress(raw,mtime=0))
summary={k:v for k,v in out.items()if k not in['switches','multiplicity_common_superlattice']}
summary['common_lattice']={k:v for k,v in out['multiplicity_common_superlattice'].items()if k!='basis'}
summary['switches']=[{k:v for k,v in s.items()if k not in['transport_matrix','multiplicity_matrix','finite_Schwartz']}|dict(finite_formula=s['finite_Schwartz']['exact_formula'],rectangular_s=s['finite_Schwartz']['rectangular_presentation']['s'])for s in switches]
summary['full']=pin(P/'CM15-common-arithmetic-Schwartz-v1.json.gz')
(P/'CM15-finite-summary-v1.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(dict(status='PASS',common_index=int(common_index),common_denominator=int(den(common_basis)),switches=summary['switches'])))
