# Theory431 geometry: receiver-local derivations

This is an advisory research packet on the admitted431 opening, baseline `f90bb7a457f4d9603c22283272645dd8ff57cb20`. Every original completion predicate remains attached to its consumer. A changed receiver is named explicitly. The completed428–430 operands remain inputs. No theorem is promoted by this file, and no full original benchmark is closed. Exact executions, written arguments, source hypotheses and unexecuted geometric steps have separate authority.

## 1. Actual central theta descent and products

The actual degree72 homomorphism has period matrix `[-18,-36;2,0]`. The intermediate degree9 map has matrix `diag(9,1)`; the complementary degree8 homomorphism has matrix `[-18,-4;2,0]`. The existing central divisor is `D=Gamma_{-phi}-63V+8H`. Its type is(1,9). The existing425 marked period basis, including its semicharacter, is essential. Put

    τg=(3+i)/15, τf=3i, Δ=diag(1,9), τ=[[τg,4],[4,τf]],
    α=(1/2,1/18), β=(1/2,1/2).

The marked sections downstairs are theta functions with characteristics α+(0,j/9), β. The holomorphic intermediate covering in product coordinates is

    z=Mw, M=[[1,-2τg],[18-6i,1]], w=(u,v).

This is reconstructed from the actual integral period matrix and complex structure, rather than guessed from the polarization type. Set

    Q=[[-36+12i,-2],[-2,4τg]], P(w)=exp(πi w^t Q w)s(Mw).

For the four product lattice periods (1,0),(τg,0),(0,1),(0,τf), the corresponding target lattice pairs (m,n) are respectively ((9,2),(0,-2)), ((0,0),(1,0)), ((0,1),(-2,0)), ((0,8),(-18,1)). The theta transformation formula and the displayed quadratic gauge give exactly the odd degree9 product automorphy: sign− for each unit and τ period, with the usual degree9 Gaussian for the latter. The constant corrections −36,0,0,72 are even integers. Thus the previous Pic0 identification is now accompanied by an explicit analytic trivialization compatible with the actual semicharacter.

The residual order9 kernel generator is q=(1/9,2τf/9). It maps to Δ(1,2)+τ(-4,0). Substitution in the actual target transformation law gives

    P(w+q) = -exp(-4πiτf/9-4πiv) P(w).

This fixes the descent lift. In the product basis

    e_ab=θ[(a+1/2)/9;1/2](9u,9τg) θ[(b+1/2)/9;1/2](9v,9τf)

the normalized lift is T(e_ab)=ζ9^(a+4)e_(a,b+2). Hence the nine invariant sections are

    S_a=Σ_(r=0)^8 ζ9^(r(a+4)) e_(a,2r mod9), a=0,…,8.

Their supports are disjoint in the product theta basis, proving independence. Each b-orbit has length9, so these exhaust the invariant space. The character offset4 is forced by the marked divisor. Replacing it by an abstract clock convention changes descent.

For the square line bundle use degree18 theta functions with characteristics(j/18,0). The canonical lift is T18(e_AB)=ζ9^A e_(A,B+4). A basis of invariants is

    U_(A,B)=Σ_(r=0)^8 ζ9^(rA)e18_(A,B+4r), A=0,…,17, B=0,1.

Write κ_j(τ)=θ[j/18;0](0,18τ), with κ_{−j}=κ_j and indices modulo18. Splitting the two summation indices in a product according to their sum parity gives the exact one-variable formula

    θ9_a θ9_c = Σ_(ε=0,1) ζ18^(a+c+1+9ε) κ_(a−c+9ε) θ18_(a+c+1+9ε).

This follows directly from m+n and m−n, including the half-characteristic phase; it is also the addition-mechanism application of Mumford I §3 and DLMF21.6. Applying it in both factors expands each S_a S_c into324 terms. The exact polynomial calculation over Q(ζ18), with only the symmetry κ_{−j}=κ_j imposed, verifies equivariance and reconstructs all81 ordered products in the36 U basis vectors. The output preserves every coefficient. It makes no multiplication-rank assertion.

Mumford I §1 supplies the theta-group/descent and invariant-section mechanism: characteristic0, separable isogeny, and the specific linearization are checked here. Later totally symmetric hypotheses are not silently applied to the odd original bundle. The canonical analytic scalar is not an algebraic coefficient-field normalization. The remaining task is an explicit comparison with the retained algebraic Weierstrass trivialization, algebraic theta constants, field embedding and descent. N/lambda, global conductor gluing, stack and original15/6/134/Work2 maps remain separate.

The callable service independently generalizes the formula to tensor power n=1,…,4. With degree d=9n and ε=n mod2, the canonical clock offset is4ε and the shift is2n. There are9n² invariants. Products land in36n² invariants, with constants θ[j/(18n);0](0,18nτ). Its positive n1 and changed n2 calls compute actual products rather than replaying saved answers. Wrong receiver, Boolean power, out-of-range index and duplicate-key requests are rejected. It is a separately callable analytic checker, not a native atlas operation.

## 2. Octic cycle sum, multiplicity and character support

Use A=x0x1, B=x3x4, U=x0^4+e x1^4, V=x3^4+f x4^4, C=x2^4, D=x5^4, K=k²A², L=l²B². The actual ambient octic is F=U²−K²+V²−L²−C²−D². Put

    Q1=k A x5²−l B x2², Q3=K²−V²+L², Q±=KU∓CV.

On the dense coordinate torus, Q1 gives KD=LC, and Q3 gives V²=K²+L². Consequently

    K²F ≡ (KU−CV)(KU+CV) mod(Q1,Q3).

Let S± be the coordinate-product saturation of(Q1,Q3,Q±). At the two genuinely changed rational fibers(k,l)=(1,1),(3/2,4/3), exact ideal computations prove (F,Q1,Q3)=S+∩S−. At the central fiber over Q(2^(1/4),i), the same equality is checked for all four(e,f) sign sectors, with k,l chosen through ζ8. Each S± has degree128 and Hilbert polynomial64t²−512t+1184; the union has degree256 and polynomial128t²−1792t+7744. The equality, rather than only K²F membership, excludes an extra coordinate-boundary component in the complete intersection.

The Jacobian singular ideals of S± become the unit ideal after torus saturation in all four central sectors. Thus every dense component is generically reduced. Saturation ensures every irreducible component meets the torus. The two signs have no shared component: on the torus Q+=Q− forces U=V=0, Q3 then imposes K²+L²=0 and F adds C²+D²=0, lowering dimension. Equivalently the checked union degree is the sum of the two degree128 cycles. Therefore the complete-intersection cycle, of degree4×8 on X, is

    [S+]+[S−]=32 h²

with generic multiplicity1. This is a rational equivalence of the union cycle; it does not identify the individual marked primitive classes or prove either surface irreducible. Stacks0B01 supplies the relevant proper-intersection/length boundary. We use generic lengths at the surface components, not a finite-intersection formula on improper intersections.

The actual diagonal μ8^6/μ8 stabilizer of a central surface has order1024. Enumerating the primitive(2,2) characters trivial on this subgroup yields14 necessary possible character components. Four are the old CM sectors, but ten others remain. All14 lie outside the binary-plane zero-pair-sum language. Triviality on the stabilizer is a necessary condition, not a nonzero coefficient calculation. A four-character conclusion from this calculation would be false.

The affine cone resolution has ranks(1,16,49,60,33,7), length5, so its coordinate ring is not Cohen–Macaulay. Seven phase translates intersect the surface in projective curves, not isolated points. Their positive-degree intersection Hilbert polynomials are retained. Consequently a naive finite length or Tor-free pairing formula cannot determine the marked coefficient matrix. We preserve the full non-CM/excess-intersection residual and the completed moving-two/six-plane operands.

## 3. CM11: a whole bounded language, not sampled residues

Work on C×C over characteristic0 containing ζ11, with C:y²=x11−1. Set A=yP−yQ, B=yP+yQ, f=A/B and L_j=xP−ζ11^j xQ. The considered language is

    g=c0 ∏_j L_j^(a_j) A^b B^c,

with all13 exponents integral. On the plus graph indexed by j, f has simple zero. In the local transverse coordinate h=L_j its leading coefficient is

    c_j=11 ζ11^(−j) x10/[4(x11−1)].

The tame formula ∂{f,g}=(-1)^(v(f)v(g)) f^v(g)/g^v(f) gives the exact11 original and changed graph residues in the output. At a branch point of this graph, ord_y c_j=−2. Therefore the residue can be1 only if2a_j+b+c=0 for every j. These11 independent linear equations force all a_j=a and b+c=−2a. The exact norm identity ∏L_j=AB then reduces g=c0 f^r, r=a+b. The graph tame symbol is(-1)^r/c0, so unramifiedness forces c0=(-1)^r. Thus g=(-f)^r and {f,g}=r{f,−f}=0 in ordinary Milnor K2.

This proves that no nonzero unramified symbol occurs in this fixed-first-entry, graph-unit language. It does not exclude sums of symbols, other first entries, additional divisors, higher Chow constructions or a nonzero regulator on a different class. The new corpus source2609.28677 prints an unstable inversion relation near its subsequent stabilization claim. On this actual ordinary Milnor receiver, inversion sends the tame value to its inverse; the checked value is not equal to its inverse. The literal unstable relation cannot be substituted into the stable tame-symbol calculation. We assert this precise compatibility failure, not a verdict on the whole paper.

## 4. Integral cotangent linking and its limits

The changed doubled receiver has actual differential d=[[0,0,g],[-2g,0,−g²],[0,0,0]]. For g≠0, choose unimodular U,V with UdV=diag(g,2g,0), allowing signs through orientations. The torsion representatives are U^−1e_i in coker d and V^−te_i in coker d^t. Rational preimages are Ve_i/s_i. Evaluation gives the pairing

    Tor H1 × Tor H3 → Q/Z, diag(1/g,1/(2g)).

Changing a preimage or a representative changes the result integrally. The radical is zero, explicitly checked for g=1,2,4,7. The chosen dual differential is d^t; reversing the shifted duality orientation negates the pairing. At g0 there is no inverse, no torsion formula and the differential vanishes.

Source2602.12795 §2.2.2 uses an inverse nonsingular symmetric surgery matrix. Our d is singular and nonsymmetric. We adapt only the rational-preimage mechanism to the two dual torsion cokernels, proving it directly; no3-manifold or TMF conclusion transfers. This supplies a previously missing actual linking form. It does not provide integral all-arity operations, a contraction discarding torsion, or a geometric Floer/brane/physical map to the old six-dimensional receiver.

## 5. Actual CM19 divisor products

For J=Jac(y²=x19−a), a≠0 in characteristic0, the CM type is{1,…,9}. A rational Hodge subspace over the cyclotomic splitting field must retain every Galois conjugate of its character. Exact enumeration shows that Hodge degree2 consists precisely of the9 opposite character pairs(j,19−j), and degree4 of their36 distinct pair products. The CM sign matrix has rank9.

Fix the actual principal theta polarization. Since the deck automorphism ρ preserves it, its Rosati adjoint isρ^−1. The actual divisor expressions

    D_j=(1+ρ^j)^*Theta−2Theta, j=0,…,8,

map under the polarization correspondence toρ^j+ρ^−j. Milne AV Proposition14.2 identifies rational NS with Rosati-fixed endomorphisms, under the algebraically closed/polarized hypotheses satisfied here. Their cosine matrix has rank9. The45 quadratic monomials D_jD_k, j≤k, have exact rank36 on the opposite-pair degree4 basis. Thus they span all rational Hodge H4 of this actual donor. This is a construction of divisor-generated classes on the donor; no original target CH2 map or period marking is supplied. The simple RM-only target still has no nonzero H1 map from this CM donor. No arbitrary-power theorem is claimed.

## 6. Same nonzero object: all16 local double-point residues

The actual same-W normalization at Eω=O has coordinates r=X/Y,h=1/Y, r³=h(1+h²), u=rk, w=(1+h²)k² and V=(1+h²)k³. At the eight double points, t4−8t²+4=0, c³=3, k²=ζct; the paired branch has k2=ζk and w2=ζ²w1. Both branches have the same V=k³. For the actual Eplus map,

    Z=−(t4−4)/(3t²), T'_i=Z*(2c/3)*(w_i−ct)/w_i².

In ambient coordinates(t,u,T,r), the two branch tangent planes have columns(1,0,T'_i,0),(0,k_i,0,1). Their determinant is ±(k2−k1)(T'_2−T'_1). Numerator and denominator are each proved units in the exact point algebra. This covers all four t roots and both k signs. Evaluating one branch ideal on the other therefore gives an actual formal regular parameter pair(r,s), rather than an unverified generic transverse model.

Each ordered cross RHom is the Koszul cochain complex with d0=(r,s)^t,d1=(−s,r), and top cohomology k. On D(r) and D(s), the top generator has primitives h_r=(0,1/r),h_s=(−1/s,0). Their difference is d0/(rs). The nonzero Čech residue1/(rs) retains the orientation; under r→ar,s→bs it scales by1/(ab), checked at three changed unit pairs. All16 local generators now have explicit punctured-chart primitives and residue classes. The residue is nonzero because its negative-negative Laurent monomial cannot be a sum of elements from the two single localizations.

Buchweitz–Flenner's trace-of-Atiyah-powers mechanism requires the full global derived/Čech representative. The calculation displays precisely a gluing term that local supertrace discards. It does not prove that any of the16 classes survives global d2 or calculate its global trace. The conductor curves, ramification charts, six old nonfree stalks and these eight double points still require one compatible global cover. The same actual F=i_*nu_*O_N is retained throughout.

## 7. New filtered lattice, with geometric guard

Two genuinely changed averaging matrices X give exact F-compatible maps by the inherited scalar-return telescope. Precision certificates prove invertibility; valuation elimination gives elementary divisors(9,10,10,11,11,11), determinant valuation62. Define Λnew=YΛsource and Filnew=YFilsource. Any supplied source integral pairing transports by(Y^−1)^t Jsource Y^−1, giving an isomorphic integral filtered module on that transported lattice.

The explicit coordinate symplectic test form has minimum valuation−22 on the standard target lattice. Thus the transported lattice cannot be silently identified with the standard target lattice. The displayed J is not asserted to equal the geometric source polarization. Actual strong divisibility, geometric polarization, a J7 lift and finite PD/Nygaard/solid comparison remain missing. Analytic431's horizontal perfect-complex-to-finite-root construction is only a detector map and supplies none of these maps.

## 8. A geometric CM-order isogeny, distinct from tensor index2

For the root chosen doubled rank8 torus, J²=−15 and the retained alternating form E has even off-diagonal block G. Enlarge the lattice by (e_i+f_i)/2 for i=1,…,4, with basis B=[[I,I/2],[0,I/2]]. The new lattice index is16. The generator ω=(1+J)/2 is integral in that basis and satisfiesω²−ω+4=0, so the target has maximal order discriminant−15. The source retains order discriminant−60. The identity map of the complex vector space induces a degree16 isogeny with kernel(Z/2)^4, matrix B^−1. The form E'=B^tEB is integral and positive as a real Riemann form, and (B^−1)^t E' B^−1=E. Milne AV13.4/complex Riemann-form descent justifies the descended polarization.

Independently, the actual root CM-type cocharacter(1+sign)/2 still has denominator2 in the rank5 character lattice; its double lies in the lattice but it does not. Changing the CM order geometrically is not a half-character tensor construction. No primitive CM15 cycle, ordered four-cup, original open arrangement or period marking follows.

## 9. Support, conic fibers and cubic chart

For the actual sextic V²+u6=tz(t²−z²)(t²−4z²), consider Q=u²+ltu+ctz and B=uP2+B3 with arbitrary three and four coefficients. Division of B²+u6−G by Q gives13 coefficient equations. Saturating by lc yields the unit ideal. This excludes that nine-coefficient mixed slice only. General mixed L and q remain. The known Q=u²+tz support is the428 deck partner, intersection6, and contributes zero new supports. The remaining count stays120.

For the actual NS catalog, the three completed phase pairs(49,65),(54,72),(69,80) have the same fiber class F. All catalog curves with F.C=0 are enumerated. Their connected intersection components contain four positive primitive component sums equal to F, the fourth being(0,3). Equality to F and effectivity prove each is a complete reducible fiber: any residual effective divisor with numerical class0 would have zero intersection with an ample class. The catalog also contains one isolated vertical curve116, whose full fiber is not reconstructed. We do not call the two-component fibers I2 rather than III without local contact calculations. This is one index2 pencil; three phase pairs are not three distinct pencils. The source one-pole genus-one group-law lemma requires a rational point, which the generic index2 torsor lacks.

For cubic329, the full seven-parameter first-order exceptional chart has a4=−1/3+e and all other coordinates their exceptional values plus e v_j. A polynomial row-saturation calculation needs one division by e. A polynomial invertible change of the four limiting quadratic rows, with constant nonzero determinant, proves the same limit ideal for every v specialization in this chart. Its Hilbert polynomial is3t²+2t+1. This strengthens four paths to the entire first-order chart with nonzero a4 direction; higher-order tangential charts and full scheme flattening remain, as do original cohomology and period marking.

## 10. Mixed components and peer operands

The actual151552 next-degree columns are rebuilt from all128 completed degree5 kernel blocks over Q(ζ3,cuberoot3), preserving relation and multiplier labels. The new run extends the old28-component scope to all128 connected components. Good reduction at103 gives characteristic-zero rank lower bounds and kernel upper bounds. Nonzero finite-field nullity is not an exact characteristic-zero kernel, and no empty placeholder basis has authority. Exact number-field kernels and higher products remain.

Root431's C49 full3-torsion field proof supplies a geometric SL2(F3) cover and a free Q8 quotient of genus7. The IH Chevalley–Weil/CW reconstruction gives rational H1 dimensions14,12,12,12,48. These are current peer operands with zero duplicate geometry execution credit. Full98 integral path transport, deck matrices, old Q8 identification and original markings remain. DGR's flex maps and section-ring results are separate root-owned receivers and are not conflated with the same-W conductor.
