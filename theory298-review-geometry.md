# Theory298 — independent skeptical geometry review

Advisory review only; `automatic_promotions=0`. Campaign baseline
`27a47952336146ebc3a60fb850060889825e699b`; review checkout
`2f781ac6cd8aa895e94b0a62426f2b5ca70b9948`. Reviewed bytes and necessary
inherited premises are pinned in the JSON companion. This review makes no
authoritative atlas, grammar, benchmark, or publication changes.

**Verdict:** the three bounded conclusions withstand independent
reconstruction. No mandatory mathematical repair was found. Acceptable
authority is a receiver-local written proof conditional on the named
inherited Betti/residue and integral-generator theorems, corroborated by
exact arithmetic. It is not formal verification. The rational rank8
construction, not a speculative larger extension, is the reviewed scope.

## 1. Absolute plane calibration and the primitive/full distinction

I reconstructed the coefficient using all three separate normalization
operations, rather than inferring it from a Gram matrix. For the displayed
factor order the variable permutation `(0,1,3,4,2,5)` is even, and the
negative third complementary factor gives the raw coefficient

```
P_alpha=-512 eta^(24-a-b-c) zeta^(-a*l-b*m-c*n).
```

Theory295's oriented standard-volume residue, after reflection in the
first and second complementary pairs, is
`eta^c product_(j<5)(1-zeta^alpha_j)/(8^6 sin(a*pi/8) sin(b*pi/8))`
after division by `(2*pi*i)^2`. This retains `Gamma(3)=2`. The inherited
CI comparison is `-P_alpha/4` in this standard-volume convention. Their
product gives exactly

```
(1/512)(1-zeta^-a)(1-zeta^-b)(1-zeta^c)
          zeta^(-a*l-b*m-c*n).
```

The independent test verifies this equality for all343 characters in
`Q[eta]/(eta^8+1)`, beginning with the raw coefficient and the sine formula,
and verifies both signed Fourier rows. In particular the sign of the third
row is opposite to the first two. Translation of the compact cycle gives
the displayed label shifts. The projected Pham norm1/8 is a useful
magnitude check, but alone would not determine this orientation sign.

The saturation argument is valid for a reason stronger than rational
spanning. Slice sums give the integral presentation
`M=(Z^8/Z*1)^tensor3`; each factor is free. Cyclic neighbouring differences
span the full dual augmentation lattice, so restrictions of all translated
compact-cycle pairings generate `M^vee`, not a sublattice of unknown index.
The inherited Theory296 integral-generator theorem then makes integrality
against primitive homology equivalent to membership in M.

This does not yet give an integral middle cohomology class. The literal
degree-one plane supplements primitive homology to full homology. Its
pairing with each `v_abc` is `-1/8 modulo Z`, so the necessary and sufficient
additional condition is the coefficient sum modulo8. Full, not primitive,
unimodularity now proves

```
H^4(X,Z) intersect V_bothzero = K=ker(M -> Z/8).
```

The explicit basis `8 Pi_000-h^2`, `Pi_abc-Pi_000` consists of actual signed
integral cycles. The augmentation image in one F factor has Smith factors
`1,1,1,1,1,1,8`. In the unimodular basis of six differences and one
transverse vector, the mod8 functional vanishes on the six differences.
Thus tensoring gives `M/D=(Z/8)^108+(Z/64)^18+Z/512`; passing to K changes
only the last factor from512 to64. This independently confirms
`K/D=(Z/8)^108+(Z/64)^19`, index `2^438`, and discriminant `2^1623`.
The full plane lattice has discriminant `2^1620`, since the residual
orthogonal component of a degree-one plane is `h^2/8`, of square1/8.

Smooth relative plane families on the root-label cover transport this
integral equality to every smooth fibre. The two independent transitive
D4 root monodromies have no invariant in the rational quotient factor F,
so they yield no nonzero global flat rational class in the both-zero
receiver over the unlabelled base. Integral fibrewise realization is not
individual descent of its basis. Singular fibres remain excluded.

## 2. Actual rank8 non-Tate constructor and its precise projector scope

Both degree8 elliptic maps satisfy the literal equation. Generic fibres
have two choices for the squared ratio and four for the remaining fourth
root. At the Fermat point their differential pullbacks, in y=1, are
proportional to `-2*x^3 dx/z^6` and `2*x dx/z^6`; their characters are
`(4,2,2)` and `(2,4,2)`. The symmetry `x->i*x` acts as +1 on the first
elliptic image and -1 on the second on every smooth fibre. Consequently
the cross trace vanishes and each self trace is8; these really are two
orthogonal factors, not one factor counted twice.

The deck action on E is `(-iU,-V)`. Its pullback on `dU/V` is i, even though
it need not preserve the chosen origin. Translation has no effect on H1.
For the quartic map chi, all sixteen base points have nonzero x,y,u,v and
the ideal is exactly `(z,w)`; blowing up each point resolves the map.
Normalization on the open chart gives degree4. Its exceptional H2 is Tate,
so the nonzero H20 and H02 pullbacks remain nonzero after projection to the
unblown product. Equivariance gives `(1,1,2) tensor (1,1,2)`, precisely the
image of the degree2 elliptic quotient on each quartic curve.

The resulting Theta correspondence therefore has both nonzero conjugate
terms. Applying `[i]` on its first elliptic factor multiplies them by
opposite eigenvalues, proving rational independence of the two actual
cycles in each block. The K-average retains the anti-holomorphic pair over
surface character `(2,2,2,2)` and the holomorphic pair over `(6,6,6,6)`.
Four independent blocks times two conjugate lines give exactly rank8,
entirely of type(2,2) on every smooth fibre.

I independently counted the full comparison receiver: there are
`(7^4+7)/8=301` nonzero surface characters, and six curve characters for
each prescribed nonzero deck exponent. Source and target each have rank
`301*6*6=10836`. Together with the inherited resolved identity
`Gamma_* Gamma^*=64`, this proves the required source isomorphism; a rank
count by itself would not. Conjugating R through this isomorphism gives
the rank8 cohomological idempotent, disjoint from the zero-pair and Tate
surface receivers. Thus10179 is the combined algebraicity-projector rank,
and4528 is the remaining projector rank, not its rational Hodge dimension.

Two guards are essential. First, formula(12) is a projector **on H1**:
its displayed correspondence acts as2 on H0 and H2 of the curve. In R,
those degrees are killed by the K-average and the nonzero surface
characters, so this does not invalidate the degree-four construction.
Second, these are cohomological idempotents represented by algebraic
correspondences; Chow-level idempotence has not been proved. No integral
generation theorem for the new rank8 follows.

Changing `a_s` to `i^j*a_s` postcomposes f with `[i]^j`, leaving
`f^*f_*` unchanged. Normalized trace thus descends the projector's
cohomological action. It does not descend the eight generators
individually. A fresh bounded secondary reviewer independently checked
this section and found the same scope guards, with no mathematical flaw.

## 3. Chosen marked graphs: genuine nonvanishing, still no numeric columns

Independent exterior-algebra pairing confirms the mixed graph formula

```
(-lambda*e tensor bare + barlambda*bare tensor e)/S_E.
```

The Koszul sign is necessary: pairing with `e tensor bare` gives
`barlambda*S_E`, pairing with `bare tensor e` gives `-lambda*S_E`, and the
square is `-2*lambda*barlambda=-2*deg(psi)`. Subtracting the horizontal and
degree-weighted vertical divisors removes the other Kunneth components.

Using the literal pullback `U-cV`, the surface character `(2,2,6,6)`
retains exactly `U tensor barV` and `barV tensor U`, with coefficients
`barc*lambda/S_E` and `-barc*barlambda/S_E`. Both are nonzero for m=1,2.
The lifted e and diagonal conditions retain both lines; they do not cancel
because the lines are distinct. The actual rational divisor D0 has
nonzero conjugate components, and the resolved rank8 source/target
comparison transfers this nonzero class to the native fibre.

The inherited marked isogeny cover fixes the actual homological isogeny
and compatible fourth-root branches, not merely a j-invariant. Relative
cycle classes are flat there. Fermat rational-Hodge exhaustion places the
central native class in the marked four-space, and the exact inherited
Hodge-germ theorem then places it in V_(m/2). Since rho_q is an actual
family automorphism and squares to -1 on this rational two-space,
`C_m,rho_q^*C_m` are rationally independent and span V_(m/2).

This proves nonzero/spanning for the selected producers. It does not
compute a_m,b_m. The symbolic minor `a_m^2+b_m^2>0` is valid, but neither
entry may be replaced by a guessed rational number from degree, norm,
dimension, or the common Hodge germ. The absolute comparison with D0 and
Gamma^* of the marked residue columns remains open exactly as recorded.

## 4. Validation and retained boundaries

The independent test file imports neither the submitted geometry module
nor its inherited arithmetic helpers. Its five tests reconstruct the343
absolute coefficients, integral augmentation/gluing, both quotient
identities, the quartic and10836 character count, and graph signs and
surviving support. All five passed; the combined seven submitted plus five
independent tests passed in0.519s. No mathematical test failed. Tests are
finite corroboration, not substitutes for the inherited integral topology,
Betti comparison, smooth proper transport, or algebraic-cycle formalism.

No new external source contents were consumed or mirror files changed.
The Villaflor tar inventory was inspected, but normalization authority
remains the explicitly inherited, source-reviewed comparison theorem.
The root campaign owns blind halo, corpus observatory, trajectory policy,
authoritative integration and commits. This bounded skeptical lane does
not duplicate or silently replace those lanes. Only this review, its JSON,
and the independent test file were created.
At the root's explicit request, a scope-only clarification was also added
after geometry formula(17): cohomological, not Chow, idempotence; formula(12)
only on H1, with unwanted degrees killed in R. The final proof bytes are
repinned in the JSON; no theorem or numerical conclusion changed.

Reopen on changed orientation or CI/Betti conventions; changed integral
generator theorem; changed family, deck action, or resolution; singular
fibres; incompatible isogeny branch markings; a claimed Chow-idempotent;
integral rank8 generation; individual unlabelled descent; or a demand for
the actual numerical graph columns. `automatic_promotions=0` remains fixed.
