# Theory406 geometry advisory derivations

This is an authored research packet, not an atlas admission. The exact opening questions, receivers, historical guards and every attached source/discovery consumer are frozen in full-inputs-v1.json. The baseline is d618f53e489194855d1c52b0d69e8623740bafd8. Research began after the root BLIND FROZEN GO. Completed405 constructions are inputs, not fresh discoveries. Root owns the original marking work, atlas, ledger and Git. All computations here have automatic_promotions=0 and await independent review.

## 1. The actual conic pencil as two quadrics and its Jacobian

Use the literal compatible characteristic-zero section coefficients A_i,B_i with B_i²−A_i³=P and surface V²=P−u⁶. Put a=A_i,d=A_j,b=B_i,e=B_j, g=gcd(a−d,b−e), L=(a−d)/g, Q=(b−e)/g. For the original pair and the two changed valid pairs, g and L have degree one and gcd(L,Q)=1. The405 pencil function is

    f=[L(V+b)−(u²+a)Q]/[(u²+a)(u²+d)].

Set x=u². Eliminating V on f=λ and removing the two fixed opposite-sheet components gives H=λ²x²+Bx+C, where

    B=λ²(a+d)+2λQ+L²,
    C=λ²ad+2λ(aQ−bL)+Q²−L²(a+d).

The section identity gives Q(b+e)=L(a²+ad+d²). Consequently T=(b+e)/L is a quadratic polynomial on the coprime chart. Direct expansion gives

    B²−4λ²C=L²D₂,
    D₂=λ⁴g²+4λ³T+6λ²(a+d)+4λQ+L².

Thus the generic fibre has the birational complete-intersection model in P³ with coordinates [u,t,z,w]

    w²=D₂(t,z),       2λ²u²+B(t,z)−L(t,z)w=0.

The inverse is w=(2λ²u²+B)/L, with V recovered from f=λ. λL=0 requires separate charts; it is not silently inverted on the whole family. The first quadric has rank three on the generic smooth locus. Let Q₀,Q₁ be their symmetric matrices. The determinant quartic det(Q₀+rQ₁) supplies the same Jacobian (the degree-two Picard torsor of the quadric intersection). This also follows from the rank-three-quadric construction of Fisher, *Visible 2-torsion*, Lemmas3.1–3.2. Fisher uses Hessian matrices; our symmetric matrices divide each by two, changing the quartic by the square16 and hence not its isomorphism class.

For a quartic ar⁴+br³+cr²+dr+e, compute I=12ae−3bd+c² and J=72ace+9bcd−27ad²−27b²e−2c³. Its Jacobian is y²=x³−27Ix−27J, with j=6912I³/(4I³−J²). The exact prime4177 computation takes the completed compatible section reductions and checks the quadratic model, discriminant identity and nonconstant j for pairs(0,4),(0,6),(1,3). Each j has numerator degree24 and denominator degree22. Changed λ=1,2,3 fibres give checked elliptic curves and exact point counts. A constant characteristic-zero rational function has constant good reduction; these compatible reductions therefore prove nonisotriviality of these pencils. Coprimality and nonzero denominators are open conditions certified by the nonzero good reductions.

This supplies a Jacobian and nonisotriviality, not a rational point on the genus-one curve. The known degree-two multisection proves index divides2. Integral NS gluing could still supply an odd-degree section. Exact index, global singular fibres, Mordell–Weil group and the elliptic-surface algorithm remain open. Root's new original anti8 coordinates are separate inputs; the historical eight Hensel labels have not been matched to a single complex embedding.

## 2. Special a=1/3: coefficient scheme, split conics and 36 actual lines

For P=t z(t²−z²)(t²−z²/9), write A=a t²+b tz+c z² and B=d t³+e t²z+f tz²+g z³. The seven coefficients of B²−A³−P generate the actual coefficient ideal over Q. The computed Groebner basis has148 elements; the quotient has dimension zero and length240. The coefficient Jacobian determinant is invertible in this quotient, so the cover is finite étale. Imposing b²−4ac=0 leaves length12.

Those twelve degenerate sections have the explicit equations

    g⁴=−1/34992, c³=g²,
    a=−3c, b=−c/(54g²), d=−1/(36g), e=−9g, f=1/(36g).

Let k=1/(108g²), so k²=−3. Then A=c(z−kt)² and B=g(z+kt)³. Choose h²=−c. Each associated conic splits into two distinct lines

    u=±h(z−kt),       V=g(z+kt)³.

Each ideal is saturated and prime: after the linear equation and V-cubic relation its graded quotient is a polynomial ring in two independent degree-one variables. The factors are distinct and multiplicity one. Put r=z+kt, s=z−kt, U=u/h, v=V/g; h⁶=−g². The surface becomes v²=r⁶−s⁶+U⁶.

Over Q(ζ₁₂), three explicit families give36 lines:

    A: U=αs, v=±r³, α⁶=1;
    B: U=βr, v=±i s³, β⁶=−1;
    C: r=αs, v=±U³, α⁶=1.

Every defining ideal is checked on the surface. Families A and B account for the24 split-conic lines; C adds12 branch-line divisors. The original coordinate equations require the indicated algebraic inverse scaling, not only Q(ζ₁₂). A smooth rational line on the K3 has square−2. Opposite lifts of the same projected line meet with total multiplicity3. Distinct projected lines meet once precisely when their cubic v-values agree at their unique intersection; the code checks that this point is away from the branch locus, so no hidden tangency multiplicity enters. Exact cyclotomic linear algebra gives rank10 for A+B and rank14 for all36. These numbers explicitly preclude calling this a full rank20 basis.

The remaining228 conic sections, their intersections with these lines and the old relative18, all84 expanded composite ideals, marked specializations and monodromy/descent remain open. Finite étaleness of this coefficient cover is not global monodromy identification. These new ideals are actual producers for the special-fibre question, not a rebranding of the prior recursive84 portfolio.

## 3. Hermitian division, full 2-torsion evaluation and a prime-to10 retract

Retain the original field K=F₃⁶ with generator a, multiplicative generator g, i=g¹⁸², c=g¹³. The Hermitian curve is H:X²⁸+Y²⁸+Z²⁸=0. The degree56 cover p:H→C₇ is x=−(X/Z)⁴,y=(Y/Z)¹⁴, with C₇:y²=x⁷−1. The degree98 map q:H→E, E:y²=x³−x, is obtained from U=(X/Z)¹⁴,V=(Y/Z)⁷,W=U/i by

    x_E=2(W+1)/V²,       y_E=4(W+1)/V³.

The boundary V=0,W=1 maps to O; V=0,W=−1 maps to(0,0); Z=0 maps to(±2,0). These exact boundary values are essential when summing divisor pullbacks.

Let M12=[[c,c,0],[-c²⁷,c²⁷,0],[0,0,1]], and M23 the adjacent-block version. Write M=q_*(M12M23)_*p* and N=q_*(M12M23M12)_*p*. The completed405 computation proves that M kills all geometric J₇[2], hence M=2φ for a unique actual homomorphism φ overF729, with n(φ)=9, n(N)=60, B(φ,N)=−3. This is integral divisibility of morphisms, not merely rational division of a Tate matrix.

We now evaluate φ on every branch 2-torsion class δ_k=[(ζ₇^k,0)−∞]. Put a_k=ζ₇^k. Choose r_j²=a_k−ζ₇^j for j≠k and form R(z)=∏(z+r_j)=E(z²)+zO(z²). Set

    u(x)=−E(a_k−x),       v(x)=(x−a_k)O(a_k−x).

The exact polynomial identity x⁷−1−v²=(x−a_k)u² gives a degree-three divisor D_k with 2[D_k−3∞]=δ_k (the sign is immaterial for δ_k). Evaluating M(D_k−3∞) therefore evaluates φ(δ_k), independently of the chosen half because M kills J[2]. The script splits supports over F₃⁵⁰⁴, pulls each point back through all56 p-preimages, applies M12M23 and q, and subtracts the ramified infinity pullback with multiplicity two.

The seven exact images are respectively

    (2,0), (1,0), (2,0), (2,0), (0,0), (1,0), (1,0).

They lie in E(F3), are 2-torsion, and sum to zero. The six δ₀,...,δ₅ form a basis of J[2]. With E[2] basis(0,0),(1,0), this gives a complete2×6 matrix of the actual φ. Let σ:x→ζ₇x. For Φ=(φ,φσ,φσ²):J₇→E³, the resulting6×6 matrix has rank6 overF2. Therefore Φ is an isogeny of odd degree: a positive-dimensional kernel would contain nontrivial2-torsion, and a finite even-degree kernel in characteristic3 would have a nontrivial2-primary part. The changed triple(0,1,4) also has rank6. The hostile triple(0,1,3) has rank5; this prevents an odd-degree certificate, but does not exclude an even-degree isogeny. All35 triples were evaluated. Exact degree and polarization matrix remain open.

For the distinguished δ₇=δ₀, φδ₇=(2,0) is nonzero, whereas Nδ₇=0 is inherited. In the old2-saturated rational plane mφ+nN kills δ₇ exactly when m is even, forcing even norm. The deck translate escapes that bounded obstruction: ψ=φ(1+σ²) kills δ₇ because δ₀ and δ₂ have the same image.

The exact norm is obtained by Lefschetz traces on all56×98 deck products. For semisimple projective matrices we count Hermitian points in eigenspaces; nonsemisimple products use the full zero-dimensional fixed schemes. Eight changed matrices in each computation were independently checked by scheme lengths. Let D=diag(g^(104·4),1,1), so pD=σ²p. The trace calculations give

    n(M)=n(MD)=36, n(N)=60,
    B(M,MD)=−6, B(M,N)=−6, B(MD,N)=18.

Here B is half the H¹ trace of the Rosati composition; n(f)=B(f,f). Since Rosati-fixed endomorphisms of E are integers, the symmetric mixed composition is[2B]. It follows that

    n(ψ)=(36+36−12)/4=15,
    B(ψ,N)=(−6+18)/2=6,
    η=ψ−N,       ηδ₇=0,       ηη†=[15+60−12]=[63].

Thus η is an actual surjection overF729 killing δ₇, with scalar63 prime to2 and5. After coefficients Z_(2) or Z_(5), η†/63 is a section. This is a genuine bounded CRT2/5 producer. The hostile ψ has odd norm15 but fails the prime5 condition; φ has norm9 but fails δ₇. The raw deckN receipt abbreviates its first map as M in a literal text field; the executable actually uses M12M23D, and Hermitian-prime10-retract-output-v1.json records this explicit qualification.

No full integral Hom lattice, F3 descent, degree-one NS/Chow class, original rank10 state map or physical receiver follows from this retract. The same-field isogeny and scalar retraction are useful inputs to those exact questions. The separately callable service only accepts the fixed receiver and three distinct deck exponents0..6; it returns a bounded odd-isogeny certificate from the pinned actual2-torsion table, rejecting wrong types, duplicate shifts and rank5 candidates.

## 4. Actual coefficient-three A5 de Rham and its remaining interfaces

For C:y²=x⁵−c overF3 with c=1 or2, set ω=dx/y. On the finite/infinity two-chart cover use triples(α_finite,α_infinity,h) satisfying α_finite−α_infinity=dh. A basis is ω,xω and

    e₁=(0,−c x⁻²ω,y/x),
    e₂=(−x²ω,−2c x⁻³ω,y/x²).

Regularity follows from the finite/infinity orders; d(yxⁿ)=[n(x⁵−c)xⁿ⁻¹+(5/2)xⁿ⁺⁴]ω verifies the cocycle equation. These are the explicit hyperelliptic Čech representatives of Köck–Tait Theorem3.2 with chart labels adjusted to this convention. Cubing h gives h₁³=yx²−c y/x³ and h₂³=y/x−c y/x⁶. Removing the regular chart coboundaries yields

    Fω=F(xω)=0,       F e₁=−c xω,       F e₂=e₁.

The cup pairing is symplectic with cross blocks±I (a common residue orientation does not affect V); μ5 weights force the e_i-e_j pairings to vanish. With J=[[0,I],[-I,0]], V=J⁻¹FᵗJ. For the baseF3, coefficient Frobenius is trivial; over an extension one must restore semilinearity. Exact checks give FV=VF=0, imV=kerF, imF=kerV and ranks(F,F²,F³)=(2,1,0). Hence p-rank0 and a-number1. The hostile c=0 is singular and rejected.

This is the full rank4 smooth proper de Rham/BT1 input of the actual A5, a genuine advance beyond a finite formal multiplication jet. It is not the rank10 original state complex, full95 filtered cup/MHS recorder, singular derived Witt complex, solid nearby extension, or a ring map between their coefficients. A map to a finite-length torsion Witt module from a free crystal must retain its kernel and torsion; reversing it into a torsion-free crystal cannot preserve nonzero torsion. The exact coefficient/state chain map and same-open comparison are still missing. Peer integral-history records are consumed at their separate authority, never substituted by rank or resemblance.

## 5. Conductor cross-Ext, global Hamiltonian flux and original Čech debt

Use A=k[x,y]/(f), f=y²−sxy−x³, and normalization B=k[q], x=q(q−s), y=q²(q−s). The presentation matrix

    φ=[[-y,−x²−sy],[x,y]]

satisfies φ²=fI. On B it becomes x[[-q,−q²],[1,q]]. The transpose Hom differential has kernel B(1,q) and image q(q−s)B(1,q). Thus every positive local Ext_A(B,B) is B/(q(q−s)), length2, and the cross version for normalization line bundles L,M is twisted by L⁻¹M restricted to the conductor. Multiplication by q on basis(1,q) is[[0,0],[1,s]]: the split node for s≠0 collides to a nonreduced dual-number module at s=0.

For the proper arithmetic-genus2 curve with elliptic normalization ν, Hom_C(ν_*L,ν_*M)=ν_*(L⁻¹M). The local-to-global sequence for Ext1 is

    0→H¹(N,L⁻¹M)→Ext¹_C(ν_*L,ν_*M)→H⁰(Ext¹_sheaf)→0,

because H² on a curve vanishes. Hence selfExt1 has dimension3, while a nontrivial degree-zero ratio has dimension2. In a cross family with one line fixed and the other universal, the local term retains the completed405 nontrivial Poincaré restriction to2p. In a universal self-End family, the line ratio cancels; it must not be called the same nontrivial Poincaré jet. This distinction obstructs a false local-to-global identification of the fine compactified Jacobian chart. All global moduli identifications, determinant theta descent and original universal15/6 localization/push maps remain.

For the physical moment carrier, an anti-diagonal translation(v,−v) of A×Abar restricts to the closed one-form2ι_vω_A on the diagonal A. Its periods on the four torus cycles give a nonzero vector whenever v≠0, so it cannot be induced by a globally Hamiltonian function. Explicit changed vectors and the zero control are checked. The earlier θ-only moment functions have exact differentials and all four periods zero; their constant kernel persists, and they do not create the torus translation response. This is a concrete global flux obstruction on the actual carrier. It does not compute the six constrained disk responses, prove quilt compactness/transversality or supply the original three ambient Čech cochains.

The conductor curveExt calculation is not Ext of its graph sheaf in a fourfold. Full Atiyah/Kuranishi, corrected HKR/cap-trace, ideal regularity and the actual categorical filtered map require the fourfold resolution and the correct original extension receiver. Buchweitz–Flenner's trace/Atiyah diagram and Pridham's obstruction theorem preserve this distinction: vanishing of a traced obstruction is not injectivity or unobstructedness of every object.

## 6. New full rational-Chow twists, but no viable semiregular replacement

The completed norm map Pic⁰(N)→Pic⁰(A) has connected kernel K of dimension3. Choose a nonzero L∈K[5]. There are5⁶ such torsion points including zero over an algebraic closure. Since5c₁(L)=0 integrally, ch(L)=1 in CH*(N)_Q. Proper GRR gives full ch(ν_*L)=ch(ν_*O_N) in rational Chow, including ch3 and ch4, with exactly the same support, and Norm(L)=O exactly. The normalization pullback modulo torsion recovers L, so these are nonisomorphic sheaves. This tests and satisfies the full rational-Chow condition, stronger than checking only a norm equation.

The construction can spread after a finite étale base change on a smooth local relative Picard-kernel family; flatness and constant kernel dimension are explicit hypotheses. Thus moving eligible donor directions are not excluded by the earlier fixed-A Hodge obstruction. However every simple universally gluable object with this same ch2 has the inherited Euler obstruction ext2≥142, whereas HH_-2 has dimension28. These torsion-twisted objects therefore do not provide an injective semiregularity map or the requested viable full-p replacement. Integral Chow equality is not asserted. The genuinely viable-object question remains, and the actual three Čech directions are not inferred from the existence of these twists.

## 7. Refined octic corner on the actual leaf

Use the prior actual map to the Fermat octic

    [Aqx:Aqy:Czq:u:v:Dzq]

and target equations Q₁=x₂²−a x₀x₃, Q₂=x₅²−a x₁x₄, a⁴=−2, with branch W_±=x₀⁴+x₃⁴±i(x₁⁴+x₄⁴). On the open where the other branch is a unit, (Q₁,Q₂) is the codimension2 regular ideal of the chosen branch. Pullback gives q r₁,q r₂ with

    r₁=−aAux+C²qz²,       r₂=−aAvy+D²qz².

The residual Jacobian in(A,q) has determinant a z²(C²vy−D²ux). On its unit open, the residual ideal is(A,q), so E∩{A=0} contributes a genuine codimension2 corner with multiplicity one. A concrete point x=1,y=0,z=1,C=0,D=1,B=1,u⁸=−1 gives determinant−au≠0.

For the common divisor E=(q), the localized excess term is i_*c₁(f*N_Z/X−N_E/Y)=i_*((4H−E)|E). The geometric identification matters: on q=0 with B,z units, E is the strict transform of the original C_t point w=0, not itself a blowup exceptional divisor. Away the blowup centres its normal line is constant and f*O(1)|E is trivial, so this generic open contribution has zero c1. This says nothing about the global correction at removed corners. The other seven charts, genuine exceptional divisors, all24 original class columns, moving rigidification and Brauer descent, and another nonzero rational-k branch are still required. No full refined pullback was inferred from a generic zero.

## 8. Changed CM15, CM19 and cubic producers

On the actual genus7 Jacobian J(C15), take the genuine vector bundles E_m=[m]_*O(θ) for m=2,3. Finite étale pushforward gives rank m¹⁴. GRR in cohomology gives ch(E_m)=m¹⁴exp(θ/m²), hence c5(E_m)=binomial(m¹⁴,5)m⁻¹⁰θ⁵. The exact symbolic calculation evaluates all12 original exceptional cups and obtains zero. Tensor, dual, Schur, extensions and cohomological Fourier–Mukai operations retain the same divisor-generated algebra for these inputs. This excludes this actual bundle mechanism; it does not classify projected subobjects or every bundle. Nondivisorial producers, actual same-surface H1 maps, switches and full1001 marking remain.

For CM19, change to the nonrational donor λ²−λ−1=0 in the actual family Y¹⁹=t(1−t)¹⁸(1−λt). At191 the two embeddings are103 and89. Exact character counts overF191 andF191² produce the E=Q(ζ19) Frobenius trace and discriminant for each. Both discriminants are nonsquares and trace²/determinant is nonintegral. The inherited exact criterion therefore excludes the specified E-linear rank-one CM factor after finite extension at both embeddings. This is a new eligible isolated donor test, not an exclusion of all special donors. Full CM type, polarization, field and the six mixed CH2 supports remain for another candidate.

For the literal cubic329, change the hyperplane from x5=0 to x4=0, now allowing x5. In every one of the10 standard Gr(3,5) charts, substitute the universal plane into the actual cubic and solve its coefficient ideal. Each is the unit ideal overQ, with exact Groebner certification. There are no planes in this changed hyperplane overQbar. This does not cover planes outside the union of those two hyperplanes, other surface degrees, or Fano cycles outside V. No class outside V has been manufactured.

## 9. Historical reopening: the field and domain of the CM11 torsion detector

The actual D=Σ_{i=1}^5(1−ζ11^i)_*[C11]−11[C11] satisfies4D=0 overF243 by the completed integral parallelogram argument. The Bloch map has geometric domain CH⁴(J11_bar)[2∞] and target H⁷_et(J11_bar,Q₂/Z₂(4)). It is not arbitrary H⁷(Z/4), and codimension4 injectivity is not supplied. The source Alexandrou–Schreieder, §3.1 formulas(3.1)–(3.4), makes the required cycle/cochain lift explicit.

On the inherited actual order11-invariant exterior7 marking, replacing F by F⁵ changes the fixed target from(Z/2)² to(Z/2)¹⁰ at both mod4 and mod8. All observed groups have exponent2. This historical reopening prevents silently applying an F3 fixed target to an arbitrary F243-defined class.

For this particular D there is a further exact descent. Q(a)=a_*[C] satisfies Q(1−ζ^-i)=Q(1−ζ^i), because the pointed Abel curve is preserved by ζ and by sign. Frobenius3 permutes the five signed index classes in the cycle(1,3,2,5,4). Their integral sum therefore descends as an actual cycle D0 overF3. Transfer gives20D0=0, without dividing by5 in integral Chow. Let T=5D0; then4T=0 and res(T)=5D=D. Thus the geometric2-primary D has a4-torsion F3-defined representative and its geometric Bloch image lies in the smaller F3 fixed target. This restores that target for the actual class while retaining the F243 warning for other classes.

The value of D is not computed. It still requires a rational-equivalence bounding chain and its normalized étale/Bockstein cochain. A nonzero target cannot establish vanishing; a finite target vector chosen without a cycle lift is not an Abel–Jacobi value. Arbitrary CH1 generation/kernel, integral NS/physical marking and the independent order5 translation cycle remain separate.

## 10. Peer producers, authority and exact residuals

Root's actual-conic-orbit-v2.json reports96 actual complex-embedded conics, anti8 rank8 and Smith invariants all1, using the exact CI residue construction and independently checked b1/b3 transport. This is consumed as a peer candidate pending its fresh review, with zero geometry execution credit. It changes the original anti8 producer question, but does not identify the old eight Hensel-labelled branches, the remaining invariant NS, compact134 or special84/octic markings. The geometry pencil coefficients remain on their own compatible algebraic branches. No p-adic label has been identified with a real root by ordering.

All27 tests have individual result/residual records. All612 owned literal bindings,1006 watched producer bindings,543 inherited discovery consumers and113 source consumers are preserved by exact pinned full records. Companion rows are indexing and receiver-local applicability checks, not hundreds of independent mathematical results. The packet has no native ports, no Lean proof and no authority to close a broad parent. The proposed callable service is a fixed-receiver checker with a typed bounded domain; registry admission belongs to root. The strongest immediate successors are: use η in the literal degree-one/CRT equations, compute exact Φ polarization/degree and descent, complete the octic chart corrections, compare the special36 lines to the relative18, and supply the original coefficient/state and Čech/Atiyah maps.
