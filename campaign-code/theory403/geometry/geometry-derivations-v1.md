# Theory403 geometry: inverse domains and receiver changes

This is an advisory mathematical packet. The frozen blind packet preceded all source work. The current qualified Theory402 records are inputs; no historical missing operand is reinstated. Computations are exact Sage10.9 or rational Python computations, not Lean proofs. Root review is required for every proposed result.

## 1. A complete rational class space, and a smaller effective equation domain

Let S be the literal rho18 double sextic and A=Eplus×Eomega. The actual correspondence C from402 identifies T(S) with W=H1(Eplus)⊗H1(Eomega), with CC^t=12 on W. The elliptic curve Eplus has j=-3472875/4, hence is non-CM: a rational CM j-invariant is an integer. Eomega has CM by Q(omega), omega²+omega+1=0. They are not isogenous.

The Hodge group of H1(Eplus) is SL2, that of H1(Eomega) is its norm-one CM torus. The product has no nontrivial common connected quotient: the first is semisimple and the second commutative. Thus the Hodge group on their direct sum is the product. Its commutant on W is Q(omega); equivalently End_HS(W) has rational dimension2. This also proves W has no rational (1,1) vector. The nonzero actual C identifies this statement with End_HS(T(S)); no period coincidence is substituted for a map.

Kunneth and H1(S)=H3(S)=0 now give

    Hdg4(S×A,Q) = Q[pt×A] ⊕ Q[S×pt]
                  ⊕ NS(S)_Q⊗NS(A)_Q ⊕ Hom_HS(T(S),W).

The other mixed summands have no rational Hodge vectors, because T(S) and W have no rational (1,1) vectors. NS(A) is the rank2 hyperbolic plane since the elliptic factors are not isogenous. The dimension is therefore **2+18·2+2=40**. The existing 10 invariant curve classes and the eight primitive anti-invariant Poincare-descent classes give a rational NS basis. Together with the two factor classes and C,sigma C they give a complete rational cycle-class basis. This proves algebraicity on this literal product using its already constructed correspondences; it is not a new general Hodge theorem.

`class-portfolio-output-v1.json` supplies the new exact 40×40 intersection matrix. Its blocks are U, G_NS⊗U, and [[48,-24],[-24,48]]. Its determinant is -601157982486528 and its rank40. The trace-pairing matrix is half the last block, [[24,-12],[-12,24]]. The computation solves changed signed rational inputs across all blocks, while an added orthogonal coordinate defeats projection-only certification.

There is an explicit rational marking useful for a real constructor without falsely claiming the original Pham comparison. Choose actual symplectic Betti bases of the two elliptic curves, with sigma on the CM factor represented by J=[[0,-1],[1,-1]]. Mark T(S) by C^t(w_i)/12. Then C is the identity map to W and sigma C is S=diag(J,J). A full rational H4 input is encoded by two factor coordinates, 18×2 divisor coordinates, 18×4 NS-to-W coordinates, 4×2 T-to-NS coordinates, and a 4×4 transcendental correspondence matrix: 134 coordinates total. This last block uses the polarization identification between tensors and correspondence maps. It is not a raw de Rham coefficient list. In these coordinates a class is Hodge precisely when both off-type blocks vanish and its last matrix is aI+bS. The proof above makes this an exact membership criterion on **already supplied exact coordinates in this marking**. It supplies no conversion of approximate periods or the original ordered Pham data.

For a candidate matrix M compute u=6Tr(M), v=6Tr(S^-1 M), then a=(2u+v)/36, b=(u+2v)/36. `reconstruction_service_v1.py` checks the full matrix residual and all80 off-type coordinates, not only u,v. It rejects a changed off-diagonal matrix, a mixed Hodge coordinate, a different marking, floats and booleans. It returns all40 rational coefficients on valid inputs.

The effective projective-ideal output presently has dimension **24**: two factor cycles, 20 products of the ten explicit invariant divisors with F1,F2, and the two graphs. The other16 divisor products have actual algebraic producers but their anti-divisor eliminations are still unfinished. The service reports this incompleteness instead of claiming complete equations. Its conversion uses

    [W0]=8[pt×A]+3[S×pt]+h⊗(3F1+4F2)+C,
    [sigma W0]=8[pt×A]+3[S×pt]+h⊗(3F1+4F2)+sigma C,

with h=L0+ + L0-. Thus aC+b sigma C is output as aW0+b sigma W0 minus the explicitly listed nontranscendental correction. All coefficients are signed rational cycle coefficients; no K-class identity is inferred. The supplied functionals and full marking are essential input obligations.

## 2. Actual projective graph equations

The new closure lives in P(1,1,1,3)×P(2,3,1)×P(1,2,1), with coordinates (t,u,z,V),(X,Y,e),(T,Z,h), over Q(c), c³=3. The ambient equations are

    V²=tz(t²-z²)(t²-4z²)-u⁶,
    Y²=X³-e⁶,
    Z²=(T+2h)(T³-3Th²+(10/3)h³).

Put w=Xu². Impose

    Ve³=Yu³,
    ctwTe²z=w²h+c²t²e⁴z²h,
    3tw²Zz=c(t⁴-4z⁴)(w+cte²z)e²h²,

and saturate by zehtuX. The resulting exact Groebner ideal has275 generators and multicone dimension5, hence projective dimension2. All generators are checked for the three gradings. Dehomogenization is the already proved irreducible affine graph. Saturation therefore gives precisely its reduced closure; its generic multiplicity is1 and its degrees are3 to S and8 to A. The raw cleared ideal is strictly larger as a scheme and is rejected. A first draft omitted an e-factor; its dimension test failed. The corrected version checks all multigradings before saturation and passed.

The CM translate uses the point map X↦omega X; its ideal uses the inverse substitution X↦omega²X. This orientation is explicit in `equation-portfolio-v1.json`. Ten invariant divisor ideals are included over Q(c,i,omega). The point cycles and F1,F2 are actual projective points/factors. Every 24-domain output is thus a list of actual projective polynomial ideals plus rational coefficients. Weighted projective space is a projective ambient space; ordinary projective ideals can be obtained by the specified Veronese embeddings and Segre, but those expanded ideals are not claimed. The normalization-pushforward perfect object still requires its proper resolution and is not identified with an arbitrary structure sheaf of this closure.

## 3. Reconstruction literature implemented, including a real hostile

Cifani–Pirola–Schlesinger2104.05576v1 Theorem1.1 gives a precise ACM curve criterion: if the containing surface degree s satisfies s≥2e(C)+8-s(C), reconstruction works at level e(C)+3. Proposition4.6 computes the annihilator by maximal minors of the augmented Hilbert–Burch matrix. The new executable constructs an actual smooth quartic determinant containing the twisted cubic, checks smoothness via the saturated Jacobian ideal, and recovers exactly its three quadrics from those minors. A changed projective-coordinate curve has a different ideal. At surface degree3 the same mechanism has seven quadratic annihilator directions and is rejected by the degree criterion. The smooth rational quartic parametrized by (s⁴,s³t,st³,t⁴) is also computed: its linear restriction has rank4 while h0(O_C(1))=5, so it is not ACM; the source's nonperfect level3 example cannot enter the ACM criterion. These are changed source receivers, not a claimed transfer to a codimension2 correspondence in a fourfold.

A stronger codimension2 hostile is implemented from Duque Franco–Villaflor2112.14818v2. On the Fermat quartic fourfold take c0=zeta8^-3(3+4i)/5 and c2=c4=zeta8^-3. The literal source polynomial P is the product of three degree2 divided-difference polynomials. Its degree1 annihilator has exactly three generators x_even-c_even x_odd. The source period formula supplies all243 affine Pham periods; a computed algebraic scalar normalizes all of them to rational numbers. Thus this is an actual rational Hodge-class example under the source residue normalization. Nevertheless substituting the three apparent plane equations into F gives a nonzero quartic. The executable rejects containment. No integral projective saturation or degree8 counterexample is inferred. The source's dimensions and degree restriction are checked: n=4,d=4 satisfies d≥2+6/n. This goes beyond a fabricated linear-algebra near-zero example.

Movasati–Sertöz already covers cases beyond complete intersections, so that label cannot establish novelty. Here the new contribution is the receiver-local combination of a complete rational40 class criterion, a fully marked residual check, and an explicit24 equation domain, with the remaining16 equations and original marking still open.

## 4. The native octic degree6 map becomes explicit

At u=0 write E:y²=x³+8x²+8x and omega²=-2. The actual degree2 endomorphism has x_phi=-(x+8+8/x)/2 and y_phi/y=(1-8/x²)/omega³. Use the elliptic addition law to form alpha=phi-[2]. The executable verifies the elliptic equation, alpha^*(dx/y)=(omega-2)dx/y, and rational map degree6. Its exact squarefree kernel polynomial is

    x³+((16-4omega)/3)x²+8x.

The cyclic kernel is reconstructed as the sum of the order2 subgroup (0,0) and its order3 subgroup. The quotient is computed as a degree2 then degree3 isogeny; Sage's direct even-degree Kohel entry point did not support this kernel, so no failed call is used as evidence. The quotient j is exactly8000. For the moving family y²=x³+8x²+8(1+u)x, the order3 point's x-coordinate is the selected etale root of

    3v⁴+32v³+48(1+u)v²-64(1+u)²=0.

Its derivative at the selected origin root is nonzero. A genuine Hensel branch through order6 is serialized. The rational alpha equations give an explicit graph ideal at the calibration point and a finite algebraic moving-subgroup construction. The branch isomorphism to J_t must retain alpha at0; j equality alone is insufficient. Theory296's native k=1 germ is a completed input. The degree64 resolution, exceptional corrections, both full24 class columns and a second k branch remain unfinished. This packet does not relabel relative existence as missing.

## 5. The same nonzero kernel has a smooth translation orbit

Let F be the actual simple normalization-pushforward kernel on X=S×A, with support W0. Translation on A produces an actual algebraic family F_b=(id_S×t_b)_*F for b∈A. Its stabilizer is finite: a positive-dimensional translation subgroup preserving W0 would preserve a finite generic fibre of W0→S, which is impossible. In characteristic0 the orbit map therefore has injective differential. Consequently **ext1(F,F)≥2**, strengthening the existing identity to ext2(F,F)≥146. More importantly, the two-dimensional translation orbit is a smooth actual family through F on the fixed X. All its intrinsic obstruction classes vanish, despite noninjectivity of the full semiregularity map. This is not a new ambient K3 deformation and does not identify any of the three original Cech directions.

Combine translations with the previously constructed joint a-family of S_a and A_a. This gives a three-dimensional algebraic family of pairs over an etale/shrunken base. The varying a-direction has nonzero elliptic j derivative, so it is independent of the two fibre translation directions. Mixed parameter obstructions on this actual family vanish because the family exists to all orders; this does not say arbitrary mixed Atiyah products vanish. In particular, the requested fixed-donor ambient deformation remains separate.

A genuinely different full object is supplied by the relative Fourier–Mukai transform along A, using its normalized Poincare bundle. On a generic S-fibre, F restricts to a length3 zero-dimensional sheaf on A, whose transform is a rank3 vector bundle. Thus the transformed perfect object has generic rank3, whereas the prescribed support kernel has ch0=0. The transform is an equivalence (identify the principally polarized A with its dual), so its self-Ext groups are unchanged and the target HH_-2 still has dimension28. This explicit different object fails both the full support predicate and semiregularity. It does not exclude non-equivalent objects with another full class.

## 6. The source supplies an actual comparison of obstruction theories

Pridham1208.3111v4 Remark2.28 gives, for a proper map f:Y→X, the functor Rf_*O_Y and its functorial obstruction map

    Ext²_Y(L_{Y/X},O_Y) → Ext²_X(Rf_*O_Y,Rf_*O_Y).

Apply it to the actual proper resolved normalization map f0,g0. This is precisely the object F in the benchmark; it avoids silently replacing F by O_W0. Remark2.21 identifies the following Lefschetz map with Buchweitz–Flenner's exponential-Atiyah trace, and Corollary2.22 identifies its image with the corresponding Chern-character obstruction. Smooth proper characteristic0, perfect pushforward and square-zero extension are the receiver guards. On the translation/joint family every relevant full Chern character has a horizontal Hodge lift, so the source applies; for other directions it only places the obstruction in the reduced kernel. That kernel has dimension at least118 by the new ext1 bound, so trace-zero is particularly weak here.

The dense graph chart is a smooth etale cover of an open subset of the (t,u) plane: V²=P-u⁶ and w³=P have nonzero derivatives away from Vw=0. On this open, normalization is an isomorphism and the codimension2 embedding is regular. The normal Koszul model and its exterior normal Ext sheaves therefore compare the embedded support with F on that precise open. Globally the canonical sequence O_W0→nu_*O_normalization→Q introduces the conductor quotient Q. Applying RHom to this sequence retains additional cross terms; discarding them would not compute Ext(F,F). The CPS curve normal sequence and the proper-map cotangent complex now have a real comparison route, but no global normal/Ext identification or full corrected-HKR matrix is claimed. Finite characteristic Nygaard/Witt models do not replace this characteristic0 comparison.

## 7. A relative Chow identity over a genuine open base

Over the function field of the known a-family, Eplus has nonconstant j and hence cannot be isogenous to the constant CM Eomega. The already reviewed curve-motive calculation CC^t=12Pi_W therefore applies over a finite algebraic extension of that function field. Its finite rational-equivalence witnesses, proper graph maps and exceptional Tate factorizations spread over some nonempty open of the corresponding curve cover. Thus the actual relative cycles satisfy the rational Chow identity there. The extension and shrink are retained; this is a written spreading result, not an effective computation of every excluded parameter or relative resolution.

This does not require a Zariski open containing no Picard-jump fibres. Indeed there may be infinitely many special isogeny fibres. The relative Chow identity may specialize where its cycles and witnesses are defined, while the assertion that the40 classes are a complete basis requires separate fibre eligibility. A global fixed Betti marking is likewise not supplied: monodromy-equivariant or locally marked certificates are required. The CM order3 action and finite cubic coefficient cover are actual descent data; a generic group-theoretic correspondence alone is not.

## 8. CM15: a different ample surface supplies H1 but still has zero exceptional cup

On the actual seven-dimensional J(C15), intersect five general members of a sufficiently ample |mTheta|. Bertini gives an actual smooth surface T and successive weak Lefschetz gives H1(J,Q)≅H1(T,Q). Thus T supplies simultaneous actual same-surface H1 maps, including the original primitive15 factor, without assuming product domination. Its class is m^5Theta^5. Each polarization factor pairs opposite character weights. Every one of the twelve exceptional four-supports has an unmatched weight; wedging it with Theta^5 is therefore zero. All twelve literal support checks are serialized. This is a new geometric H1 producer with a bounded zero-cup conclusion, not an obstruction to all surfaces. Original rational integral1001 coordinates, nonzero ordered cups and switched CH2 targets remain open. Arithmetic Weil level cannot repair this class obstruction.

## 9. CM19: three new isolated donor exclusions

The actual four-branch family Y^19=t(1-t)^18(1-lambda t) is tested at lambda=-2,3,7. At the good prime191, exact character point counts over F191 and F191² produce the rank2 E=Q(zeta19) Frobenius polynomial. In all three cases its discriminant is nonsquare in E and trace²/determinant is not integral. If an eigenvalue ratio were a root of unity, that ratio plus its inverse plus2 would be an algebraic integer, contrary to the latter test. Hence no power of Frobenius splits the polynomial over E. An E-linear CM19 elliptic-in-E factor would have Frobenius in E after finite extension; specialization would contradict this calculation. These three literal fibres are excluded as donors for that target, while other isolated fibres remain open. The previously excluded harmonic fibre and no-constant-factor family result are inputs, not new work.

## 10. A nonlinear determinantal cubic surface and a compiler span barrier

A new2×3 matrix of quadrics on the literal cubic329 defines a proper codimension2 rank-drop surface. The exact ideal has projective dimension2 and degree36. Thom–Porteous gives its full class12h²; it does not produce an outside-V class. More generally, expected-codimension2 degeneracy loci of maps between sums of hyperplane line bundles have classes polynomial in h and hence remain in Qh². In K-theory, cones, sums, shifts and hyperplane line twists preserve the property ch2∈V when starting from line bundles and the existing V-supported objects. This is a useful construction-action guard for the compiler: repeating those operations cannot expand the marked producer span. It does not exclude arbitrary vector bundles, nonplane surfaces or a new Fano correspondence with a genuinely new class.

## 11. An actual mixed Hermitian Hom pairing

For the literal H/F729, degree56 and98 quotient maps, and M=M12M23, N=M12M23M12, the new mixed trace sums all56×98 deck products. Semisimple projective fixed loci are counted by eigenspaces; nonsemisimple loci use exact fixed schemes retaining nilpotents. Eight independent scheme computations verify the new fast method. The half-trace Rosati Gram is

    [[36,-6],[-6,60]], determinant2124.

The two maps are Q-linearly independent. Every integral combination has norm12(3m²-mn+5n²), so this generated two-map lattice cannot supply an odd-degree norm. This explicitly sharpens the required saturation/new-map obligation at2. It is not the full quaternionic mixed composition matrix, a saturated integral Hom basis, or proof that three chosen elliptic images form an isogeny. Cartier's inseparability9 constraint and original CRT2,5/delta7/descent remain independent. No characteristic0 H1 map is produced.

## 12. What the hyperelliptic quadratic law cannot decide integrally

The previous proof establishes4D=0 for the specific CM11 norm difference and therefore its Z5 equality. A new exact countermodel tests whether the same formal identities force integral D=0. Reduce Z[zeta11] modulo2, obtaining F1024, and define Q(x)∈Z/2 as the indicator of the order11 multiplicative subgroup. Q(0)=0, Q(zeta x)=Q(x), Q(-x)=Q(x), and the parallelogram law holds because x+y=x-y and2=0 in the target. The cyclotomic norm relation also holds. Nevertheless all Q(1-zeta^i), i=1..5, vanish while Q(1)=1, so D=1. Thus these identities alone cannot settle integral/Z2 D=0. This is a formal countermodel, not a realization as an actual Chow class or a proof that the geometric D is nonzero. A stronger geometric diagonal/Pontryagin identity or a torsion detector remains required. Arbitrary CH1 generation and the original physical marking are not closed.

The actual C11 crystalline gauge supplies a second concrete derived comparison. Frobenius has five unit and five valuation1 elementary divisors. It is injective integrally, with cokernel(Z/3)^5. Its derived mod3 fibre has rank5 in each of degrees-1,0, and the Bockstein from the negative group to the3-torsion cokernel is an isomorphism. Thus retaining H0 alone loses a literal connecting map. The actual physical coefficient/state square is still absent. The integral lane's new F3[e]/e10 Witt receiver has no supplied map from this C11 crystal and cannot be substituted by matching ranks.

## 13. The characteristic3 torsion calculation reaches the actual A5

The actual A5=J(C5), C5:y²=x⁵-1, has a smooth Z3 model. Its ordered Cartier matrix on(dx/y,x dx/y) has rank1 and square zero; point counts through F81 give Weil polynomial T⁴+9. Thus its Newton slopes are all1/2, its formal p-divisible group has dimension2,height4, and every3-power torsion scheme is connected. This uses the literal A5, not a silent identification with E².

Let f_n1,f_n2 be the actual formal[3^n] coordinate equations. Finite flatness makes them a regular sequence. Since d[3^n]=0 in characteristic3, the cotangent complex of R_n is[R_n²→0R_n²] in degrees-1,0. The transition R_n→R_(n+1) substitutes[3]; on conormal generators it is the identity because f_n∘[3]=f_(n+1), while its differential map is zero. Level9 has length6561. For prime-to3 coefficients, proper nearby cycles of its finite-flat good lift have geometric generic rank6561 at the unique special point, with reduced rank6560. This gives an actual integral model and negative-degree transition on A5. Explicit formal series, full inertia, coefficient3/solid comparison and the full95 filtered cup/recorder remain separate.

## 14. The conductor theta factor and actual Floer cohomology

For the retained conductor-subspace family M_ell, the finite quotient B/M_ell is O_P1(1). The determinant exact-sequence rule gives a relative determinant factor O(-1), hence inverse determinant factor O(1). On the supplied proper fixed-curve compactification with fixed normalization line, this is the actual theta degree1 along its P1 normalization fibre. It persists as a local determinant factor through the flat length2 conductor collision. No determinant of the infinite-dimensional affine B is taken, and no unconstructed global collision family or universal15/6 map is inferred. The original global stability/rigidification/wall problem remains.

For the literal moment Lagrangian, the reviewed global suspension sends it to zeroS1×Delta(P1×A5). Use the transported spin/grading and a characteristic0 Novikov field. Split Floer data and the source Kunneth construction identify self-Floer cohomology with H*(S1)⊗QH*(P1×A5). The abelian factor has no spheres; unfolding the diagonal strips gives Hamiltonian Floer theory, and the corresponding triangle/pair-of-pants identification gives the quantum product. Consequently its cohomology algebra is

    Exterior(s,a1,b1,a2,b2) ⊗ Lambda[h]/(h²-Q),

of Novikov rank64, with degree1 odd generators, degree2 h and degree4 Q. The exact cotangent factor adds no disk energy; the minimum Maslov number remains4. This is a written Floer identification using standard diagonal/PSS conventions and the newly pinned quilted source, plus exact algebra checks; no numerical disk counts or full A-infinity model is claimed. The induced metric is not preserved by suspension. The normal determinant connection is the oriented real determinant connection, with local trace dlog(3-q²), and does not erase the old nontrivial individual normal holonomy. Neither this64-dimensional ring nor unobstructedness identifies the original seven physical Fourier directions or computes the six constrained responses.

## 15. Continuing debts and source allocation

Every20 inherited question and all7 assigned discussion questions receive the families above; shared families have the explicit receiver exceptions recorded in the candidate packet. Full source/discovery consumers retain their literal questions, guarded applicability and unfinished component. No entire broad parent is closed. The completed rational class-space theorem and24-domain constructor do not close arbitrary inverse reconstruction; no approximation theorem is used as an exact-zero criterion. No native execution or formal proof is claimed before root review. Estimated substantive paper-to-execution effort is38percent, counting actual CPS/DFV constructors, exact marked reconstruction, source cotangent-obstruction application and changed finite-field/derived probes, not downloads or inventories.
