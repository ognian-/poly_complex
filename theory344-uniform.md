# Noninvertible squares, genuine image sections and finite diagram obstruction

Authority: the arguments below are algebraic proofs over a fixed commutative
ring. The executable companion is bounded to ordinary finite presentations over
`R=F_ell[x]/x^B`, at most three objects and six addressed arrows. It checks actual
nilpotent actions, not just field ranks. No condensed, solid, infinite-limit,
characteristic-zero, historical-record or projective-cycle cast is supplied.

## 1. Three functorial modules without inverses

For `D_i:E_i→F_i`, an arrow is an actual square
`D_j T_a=P_a D_i`. Its maps on kernel, image and cokernel are respectively
`T_a|ker D_i`, `P_a|im D_i`, and `[f]↦[P_a f]`. The square proves landing and
representative independence. Composition of these restrictions/quotients is
strictly functorial. Neither `T_a` nor `P_a` needs to be invertible, and dimensions
may increase, decrease or become zero.

The companion expands polynomial matrices to Toeplitz field matrices, constructs
ambient kernel/image lifts and a cokernel projection, and transports multiplication
by x through each. It verifies all ambient squares and compares the x-action
Jordan lengths with an independent Smith presentation. A zero module retains its
matrix shape; omitting that shape was a concrete first-run defect, corrected by
the local shape-aware product and independently retained zero-module controls.

## 2. Defects belong to maps, not rank profiles

Let `s_i:M_i=im D_i→E_i` be an actual section. For every arrow set

`δ_a=T_a s_i-s_j(P_a|M_i):M_i→ker D_j`.

Applying `D_j` gives zero by the square and both section equations. Thus `δ_a=0`
is exactly naturality of the chosen sections. For composable `a,b`, expansion
and cancellation give

`δ_ba=T_b δ_a+δ_b(P_a|M_i)`.

If `s_i` is changed to `s_i+h_i`, with `h_i:M_i→ker D_i`, then
`δ_a` changes by `T_a h_i-h_j P_a`. Consequently a nonzero canonical defect
does not prove absence of a compatible choice: the full affine equation must
be solved. This is an ordinary degree-one diagram obstruction; the source
paper's higher Ext² example is a distinct characteristic-zero client.

For finite free ambient modules the executable stores a generalized inverse
`S_i:F_i→E_i`, `D_i S_i D_i=D_i`, and computes
`Δ_a=(T_a S_i-S_j P_a)D_i`. Its composition formula is
`Δ_ba=T_b Δ_a+Δ_b T_a`. This is the same image defect pulled back along D_i.

## 3. Do not count phantom off-image extensions

Fix the projection `E_i=D_i S_i` onto M_i. A genuine image-section displacement
has a unique ambient extension `H_i=h_i E_i`, characterized by

`D_i H_i=0`, `H_i E_i=H_i`.

Conversely these equations identify precisely `Hom_R(M_i,ker D_i)` by
restriction. The companion solves them together with every addressed arrow
equation `(T_a(S_i+H_i)-(S_j+H_j)P_a)D_i=0`, not separately stage by stage.
Polynomial coefficients form one finite affine field system `A u=-h`.
An inconsistent system returns a left-null row λ with `λA=0`, `λh≠0`;
a consistent system returns all homogeneous directions and an actual solution.
The number of solutions counts genuine sections, not arbitrary values of an
extension on a complementary ambient summand. Empty image has exactly one section.

## 4. A noninvertible obstruction with every point split

Take `R=F_3[x]/x²`, `D:R²→R`, `D(u,v)=u`. For h in R define
`T_h(u,v)=(u,hu)` and `P=id_R`. This is a square; T_h has rank one and is
not an isomorphism. Sections are `s_k(u)=(u,ku)`. Naturality around its loop
requires k=h. Each loop separately therefore has exactly one natural section.
Retain both loop occurrences, h=0 and h=x: a simultaneous choice would require
`k=0=x`, impossible. The companion supplies the actual affine obstruction,
not just the mismatch of its preferred section.

On the forward three-object diagram with T_x followed by T_0, choose any of
the nine initial sections; the next two are forced. There are nine compatible
choices. More generally, a forward chain with image-isomorphic P arrows admits
compatible sections recursively via `s_{i+1}=T_i s_i(P_i|M_i)^{-1}`;
T_i need not be invertible. This sufficient finite criterion says nothing about
a general cyclic diagram or an infinite inverse system.

## 5. Pointed algebra realization really preserves the arrows

For any R-module M, the square-zero algebra R⊕M has multiplication
`(r,v)(s,w)=(rs,rw+sv)`. Every R-linear map f induces `(r,v)↦(r,fv)`,
preserving product, unit, base section and augmentation. This applies equally
to the noninvertible T_h and to every presentation arrow. Restriction to the
augmentation ideal recovers the module and its map. A section of D has target
R⊕im D, not the entire ambient algebra R⊕F. Thus the pointwise split/no-natural
section example is a genuine finite pointed algebra diagram obstruction too.

The reusable gain is lawful transport and an explicit obstruction complex
between ranks, rather than merely attaching rank labels. All finite maps,
zero modules, arrow occurrences and choices survive. Missing infinite topology,
descent, completion and native benchmark producers remain named obligations.
