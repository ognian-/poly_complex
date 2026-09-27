# Theory293 independent cross-review — native 2Z filler and skew completion

Fresh skeptical reviewer: Hodge-lane agent, not the author of either packet.
Baseline `1b1ef28e29de58fc6d965c86274361dd31107352`;
`automatic_promotions=0`. This is advisory review, not atlas promotion.
Verdict: no mathematical blocker found in the stated, guarded conclusions.

## Native Work2 filler

The native target signs and primitive ratios were independently checked
against the Theory292 blowup/edge table. In particular the original negative
E_y edge is **minus Gamma(x/z)**, although its divisor-function notation is
z/x. That is the distinction most likely to invalidate a literal chain.

For A_xy the graph is resolved by blowing up P_xy=[1:-1:0] in the already
native three-point blowup. In local coordinates w=x+y,z, f=w/(w+z), while
g=x/y is regular with value -1 at P_xy. The new graph fibre has g=-1, so
it creates no extra one-dimensional face. The f=0 divisor is E_z+L_xy,
the f=infinity divisor is W, and the exceptional g-face components E_x,E_y
have f=1 and genuinely lie outside the open cube. The displayed four
one-dimensional faces and their multiplicities therefore survive the closure
check. Double faces over the exceptional graph fibre are empty; elsewhere
they project into a finite divisor intersection set. Cyclic permutation
gives the other two graphs without changing the cubical orientation.

For the multiplication chain, the graph equation is V*N-Y*D=0 on the curve
times two projective lines. Over every local DVR, each numerator factor is
primitive, hence N is primitive. The total graph has no entire square-squared
fibre over a base point. Restricting the equation to t=0 or infinity gives
the stated vanishing orders times (V-Y); V=Y is excluded by y!=1. Restricting
to y=0 gives the two horizontal graphs. At y=infinity the primitive product
graph has the extra vertical coefficient min(sum positive orders, sum
negative orders). These components really are degenerate cycles, not zero
by rational-function equivalence. This verifies the written admissibility
and normalized-boundary argument even for opposite zero/pole orders.

An independent SymPy polynomial audit, importing neither new module, checked
all169 pairs of divisor orders m,n in [-6,6], with distinct nonzero local
units2,3. It found numerator content order0 and vertical orders exactly
(positive sum, negative sum, minimum), corroborating the all-order DVR proof.
The finite check is not substituted for that proof.

Re-expanding the literal graph terms by hand gives

    partial(A+Q-V)
      =Gamma_Ez(x/y)+Gamma_Ex(y/z)+Gamma_Ey(z/x)
       +Gamma_Dx(z/y)+Gamma_Dy(x/z)+Gamma_Dz(y/x)
       +sum_L Gamma_L(-1).

Thus precisely I_Dy(z/x)+I_Ey(x/z) is needed. Its boundary cancels the two
unwanted inverse graphs and leaves the two original negative graphs. The
W terms cancel with **minus V**, not plus V. Finally C_L(-1,-1) has second
coordinate (t+1)^2/(t-1)^2: its zero face has multiplicity2 at t=-1 and its
pole at t=1 is outside the cube. It gives -2 Gamma_L(-1), not zero. These
checks establish the claimed normalized integral identity

    partial(2(A+Q-V+J)+sum_L C_L(-1,-1))=2Z.

The16-occurrence count is correct:3 dominating graphs,6 Q chains,2 V chains,
2 inverse J chains and3 constant chains. The construction does not fill
primitive Z, contradict its order2 detector, or handle all157 seams.
The normalized/degenerate quotient must remain part of the receiver type;
this is not an equality before quotienting the explicitly retained vertical
degenerates.

## Ordinary native quadratic skew completion

The reviewer read the actual Theory286 quadratic coefficient argument and
Theory291 receiver construction. Since beta fixes T but moves the specified
s in T(theta), it must move theta; the quadratic relation then forces
beta(theta)=1-theta. Alpha fixes theta because theta lies in L. Consequently
the same fixed receiver family, not freshly fitted finite models, applies.

With X=Psi(h), d=X theta-theta X and
R=theta^2-theta+pi, the independent free-associative calculation gives

    d theta+theta d-d = X R-R X.

Since pi is central in F and R=0 in native A, the skew relation is proved
in A itself. The receiver is used only to exclude further relations. In a
polynomial or series with first nonzero left coefficient e_r, its level-r
entry (0,2r) is e_r times the unique shortest-path product of nonzero
conjugate differences. Higher powers vanish there and lower coefficients
are zero by definition of r. This proves the filtration statement and
faithfulness, with augmentation handling r=0. The completion filtration is
understood as the kernel filtration of Ahat→A/I^r, not an unproved assertion
about finitely generated extended ideals.

An independently constructed matrix audit (no imports of either new module)
checked receiver orders1,...,5,15 shortest-path leading entries, and the
skew identity. These are symbolic identities; actual-field authority still
comes from the inherited automorphism/nonzero-difference proof. Twisted
coefficient multiplication is associative since tau is an order2 field
automorphism. Separating even and odd powers proves rank4 over center
F[[d^2]], and commuting first with theta then d forces exactly that center.

Important scope distinction is correctly retained: E[[d;tau]] strictly
contains F[[d]], but containment of old F[[c]] is NOT proved. The old-c
extension is a separated left/right coefficient **module**, not a proven
coefficient algebra. Thus the original successor's precise larger-algebra-
containing-F[[c]] or common-kernel alternative is still open, despite these
genuine advances. Neither ordinary topology proves an analytic/solid cast.

## Validation and provenance

Both author suites pass independently:5 Work2 tests and4 solid tests. The
final Work2 receipt's explicit13 correction-face tables were reread before
the digest freeze, including their parameter choices and signed coefficients. An
initial invocation omitted PYTHONPATH; because glibc-local-run changes the
working directory, test discovery could not import apoly. This was a runner
configuration failure, not a mathematical/test failure; supplying the
absolute repository PYTHONPATH gave both clean passes. No source or target
artifact was changed during review.

Reviewed SHA256 digests and bounded receipts are frozen in
`theory293-review-fillers.json`. No new external source authority was needed.
No Lean proof, full-completion separation, original-c algebra closure,
primitive-Z filler or all-seam result is certified by this review.
