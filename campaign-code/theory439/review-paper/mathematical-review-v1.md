# Focused K3 manuscript review

Verdict: the main theorem agrees with the admitted, independently reviewed
complex-geometric result. The present manuscript needs the local repairs below
before an unconditional paper-level PASS. None changes the theorem or requires
new mathematical research. This review is independent of the K3 proof's author;
it consumes the previous independent K3 review and reconstructs the identities
most exposed to mistakes in the manuscript's compression.

## Required local repairs

1. **Restore the nonisogenous guard in §2.** The sentence containing
   `T(Q)=U⊕U(3)` currently states that rank-four lattice without qualification.
   The graph isomorphism `T(Q)(2)≅T(Y)` holds at every smooth parameter, but the
   displayed Gram holds only when the two elliptic factors are not isogenous.
   At the manuscript's own `a=1/3` example the transcendental rank is two.
   Keep those two statements separate. Start §3's rank-four index argument
   with the same guard; the later local-system argument supplies the extension.

2. **Identify the correct old curve in §4.** The coordinates `R,s` with
   `R=z,s=W,K=2h` describe the genus-two auxiliary curve
   `s²=R⁶+KR³+1`, not the pointed elliptic quartic `E_+`. Its elliptic quotient
   has coordinates `(T,Z)=(R+1/R,s(R+1)/R²)` and origin `(-2,0)`.
   State this intermediate identity, then identify the pointed elliptic curves.
   This is the literal comparison in the frozen old-marking proof.

3. **Fix the differential normalization explicitly.** Define
   `η_±=dT/Z`, `ωB=(dT/Z)∧dξ/η`, `ωY=du∧dX/w=du∧dx/y`, and
   `ωS=dt∧du/V` on the `z=1` chart of `S`. Under the manuscript's map from
   the pointed quartic to `E_a`, one has `ds/v=-dT/Z`. Thus interpreting
   the currently undefined `ωB` as the standard Weierstrass form reverses
   both displayed signs in §4. The identity `Ψ†j_*=2C_*` survives, but the
   claimed original marking must specify which forms its scalars use.

4. **Connect the two target models.** The invariant map in §2 lands first in
   `w²=d(X³-(u-1-a²)²)`, where `d=u²-4a²`. Add `x=dX,y=dw` to identify
   its minimal model with the displayed `Y_a`. This is an exact birational
   substitution from the frozen438 proof, and it also verifies the equality
   of the two forms used in repair3. No new degree or quotient assertion is
   required.

Exact, uniquely matching replacements are in `minimal-repairs-v1.json`.
They have not been applied to the root manuscript.

## Statement and source audit

- **Actual variety and correspondence.** The curve quotient, its pointed
  Weierstrass model, the degree-six target equation and the minimal-model
  substitution agree exactly. The correspondence uses graphs on these
  varieties. Its multiplier-six identity and index-three inclusion have the
  same source and target as the frozen proof. A rational similarity or a
  discriminant match is never used in place of the integral map.
- **Extension selection.** The four invariant mod-three lines, the marked
  second-factor line, and the Newton obstruction on `C(a,k)` are preserved.
  The cubic translation was checked independently. The argument genuinely
  retains the cube-root cover and uses the unramified valuation at zero.
- **All smooth versus nonisogenous.** After repair1, the rank-four argument is
  properly confined to the nonisogenous locus. The extension uses the full
  rank-four local systems and orthogonals of additional rational `(1,1)`
  classes. It does not transport a rank-four transcendental Gram into CM.
  Smooth parameters exclude exactly `0,±1`; the theorem makes no boundary
  specialization claim.
- **CM marking.** At `a=1/3`, translating `s` to `x=s+3` gives
  `v²=x³-27/4` and sends the distinguished point to `x=3`, hence outside
  the fixed torsion line. The stated rank-two matrix agrees with the
  independent quotient-period calculation. This is one marked CM example,
  not all CM fibres. The independent hostile fixed/fixed kernel has a
  different lattice and therefore cannot be substituted.
- **Original marking.** After repairs2–3, literal pointed-curve identity,
  cube-root choice, degree-eight graph, and factor two all match the admitted
  supplement. Equality of correspondences is only asserted on transcendental
  cohomology; no equality of Chow correspondences is inferred. A numerical
  branch-cut symplectic basis remains outside the result.
- **Kummer/Torelli source.** Garbagnati–Sarti, Lemma2.5 and Proposition2.6,
  supply integral Kummer scaling and Picard rank. Huybrechts, Chapter14,
  Corollary3.10, explicitly gives an isomorphism after extending a
  transcendental Hodge isometry for equal Picard rank at least12, with the
  allowed sign. The actual ranks here are18 or20. The manuscript's
  application matches that source; it is not a conclusion of its finite code.
- **Field and priority.** The rational twist yields a model of the complex
  carrier over `Q(a)`; the manuscript correctly retains the arithmetic
  Kummer isomorphism, Galois cocycle and explicit birational formula as debt.
  Garbagnati–Penegini §7.1 contains the cyclic-six product-quotient route with
  repeated roots. The branch multiplicities give genus two exactly. No
  uniqueness, principal polarization on the nonisogenous locus, exhaustive
  priority result or general Hodge theorem is claimed.

Two optional additions would improve self-containment without enlarging scope.
After the wedge calculation, explain `NS(A)=U(3)` using the images of the two
elliptic factors: their intersection is3, their lattice has determinant9,
and the primitive transcendental complement has determinant9, so the index
is1. In §5 give the exact source for the known quadratic base change: the
frozen436 comparison identifies `s=(r-1)(r-a²)/r`, `x_R=x/r²`, `y_R=y/r³`,
so `y_R²=x_R³-s²`, and cites Kimura arXiv:1710.04984v3 §§2.1–2.3.
This citation strengthens an existing prior-art acknowledgement.

## Validation and boundaries

`check_identities_v1.py` independently verifies nine rational identities:
both elliptic quotient equations, the pointed Weierstrass conversion, actual
product-map target, minimal target model, differential sign, marked CM
translation, Newton polynomial and cyclic-six Riemann–Hurwitz count. It ran
through the repository Sage wrapper and passed. No old lattice computation
was replayed simply for reassurance. Reviewed input pins and the exact
source windows are retained in `advisory-v1.json`.

The companion note is a separate advisory exposition of already frozen octic
and moving results. It is not evidence for the K3 theorem and creates no
promotion, new result, independent sample or research-effort credit.
