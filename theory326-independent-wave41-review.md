# Theory326 independent review — Wave41 native algebraic lane

Reviewer role: the conditioned Hodge/relative agent, separately assigned after
completing its own lane. Baseline `784353b46c6bdc5e56673657d648206b800d9fcd`.
This is an advisory review; main-agent integration alone controls authority.
`automatic_promotions=0`. No source mirror or lane implementation was edited.

## Scope and pins reviewed

Read the complete native proof document, implementation and tests, relevant
evidence records, and the following primary-source passages in place:

- `2609.33491`: marked-root compiler/coefficient/chart/determinant/fibre
  arguments; finite normalization's source-open and omitted-divisor argument.
- `2609.33488`: theorem `thm: equivalence with piecewise linear maps` and
  `ex: equivariant bundle on stacky projective line`.
- `2609.33632`: `thm:equivalence` and the Kummer construction at lines
  1775–1845.

Metadata identifies all three as v1, submitted 27 September 2026. No new
official-version-page verification is claimed. The checked raw source SHA256
pins match the lane evidence:

    marked-root.tex:  f1a9dcc45e2bf6650a9240a6a6b5f727e9d363e149f1203b31c30cab2bcc8b58
    normalization.tex: f15243d458b0ae0f19637304eb6b11bb1b68a0ebb7f4293cbeed4bba4ab8b3e6
    33488 main.tex:   646a63409463aec1247a1702a0ef83acb72ac56144e3b1ed072a16ecbac2d8d3
    33632 draft.tex:  98cce251be87af03b3107f7a1fb0db6948d2f1d0f6b09e141abdd3fabc98e334

Initial implementation/proof snapshot independently checked:

    apoly/theory326_wave41.py:
      1f4804313b6f1e4fbe199e1d503354b652894b8015746ad4e339bebf9724670c
    apoly/test_theory326_wave41.py:
      7997b0ba1d840b22bf4778d272467be87c8fbc1e80f655fe08f093c97944e24a
    theory326-wave41-native.md:
      1fde01a3b619c55e27635fb113f6efda5b27cfae2623600e2785f671c9500211

## 1. Marked-root receiver: arithmetic reproduced, consequence must stay honest

I reconstructed the three literal coordinate polynomials directly in SymPy,
without importing the lane's `Poly`, differentiation, determinant, compiler or
collision evaluator. The independent invocation used `sage -c` with explicit
SymPy rational coefficients. It returned the exact polynomial determinant
`1/2` and evaluated each of the three stated rational points to
`(-1/7,0,6/7)`. There was no numerical approximation. I also checked the
source compiler expansion and derivative-marking mechanism against the TeX.
No arithmetic error was found in the stated instance.

The reconstruction is independently exact computational evidence for the
literal characteristic-zero map, not independent provenance for the source's
general-n narrative. The map is polynomial on all affine three-space; its
output coordinate degrees are **(7,6,4)**. “Cubic” refers to the auxiliary
polynomial in T, not to the source map's degree. The publication wording
should therefore say “three-variable map associated to a cubic auxiliary
polynomial,” not an unqualified “cubic map.”

The logical consequence is significant and must not be obscured by scope
labels: a polynomial map on all affine three-space with nonzero constant
Jacobian and the displayed distinct-point collision satisfies the usual
characteristic-zero Jacobian-conjecture counterexample hypotheses. Choosing
not to promote a global conjecture-level assertion is an authority decision;
it does not make those literal hypotheses disappear. The packet correctly
does not claim independent validation of the source's all-n descent,
monodromy, normalization topology or literature-consensus statements.
Separate main-agent and, if useful, kernel-level polynomial verification is
appropriate before any global authority change. Mere source proximity is
irrelevant to this arithmetic check.

For the quartic pilot I independently expanded the compiler in SymPy at

    x=-t*a/3, y=-t^2*(1-a), z3=t*(18+4a), z4=8a-3

and reduced its difference from `T^4+T` first modulo `a^2+3`, then modulo
`t^3+1`. The result was the zero polynomial; the marking residual
`a(1+xy)-1` was also zero. The six nonzero-root points, one retained zero
root, and the absent a=-1 zero-root marking are consistent with the native
stratification. The Laurent escape path proves nonproperness directly.

One small certificate-target distinction was reported for amendment:

- The stored determinant `+2` in variables **(b,a)** for the finite-chart
  equations proves chart smoothness.
- To certify that the map to target coefficients is unramified, hold those
  coefficients fixed and differentiate in the fibre variables **(t,a)**.
  For equations `(P(t), a^2-P'(t))` at `(t,a)=(0,-1)`, with
  `P(T)=T^4+T-b` and b=0, this matrix is `diag(1,-2)` and its determinant
  is **-2**. I computed this independently as well.

Thus the unramified conclusion is correct. The fibre-variable determinant
should accompany the chart determinant so the stored test certifies the
named conclusion directly. Changing equation order changes the sign but not
the nonvanishing claim.

## 2. Stacky GL2 receiver: actual transition and descent obstruction verified

The Cox quotient action produces an actual split vector bundle. On the two
charts the coordinate calculation is

    q_v/q_u = (u/sqrt(v))^k=s^k, z=s^-2.

Thus the displayed transition direction, inverse, residual mu2 character,
and parity obstruction agree. The torus action scaling q1 by the first
factor's kth power restricts to the declared gauge character on
`lambda -> (lambda,lambda^2)`, so the framing/torus-equivariance data are
compatible, not merely appended labels. The stacky ray vector 2 and value k
give primitive-ray value k/2 exactly as stated.

For odd k the nontrivial stabilizer action prevents pullback descent from the
coarse space; for even k=2l the explicit transition becomes `z^-l`, with
trivial stabilizer. The cocycle check is an identity in independent invertible
variables. No correction is needed in this receiver. The proof remains an
explicit split GL2 pilot, not execution of the source's classification theorem
or a building-globalization result.

## 3. Kummer currents: representative-level scope and regularity are correct

The real lattice is full rank and defines a complex torus; no projectivity is
needed for the local torus/current construction. The period vector is the
correct wedge determinant of `(1,sqrt(2),0,0)` and `(0,0,1,0)`, and its two
nonzero coordinates establish irrationality of the ray. The repeated factors
give square zero.

The piecewise-polynomial bump is C^(j-1), nonnegative, even and mass one;
it is not C-infinity. The documents retain that distinction. Its vanishing
near y1 in (1/2)Z is enough to descend through the free quotient and extend
by zero near the Kummer exceptional curves. For j>=2 it is at least C1, so
the displayed closedness and primitive computation are classical, and hence
also valid as currents. The difference primitive is periodic, odd and zero
near both fixed-point levels because both half-circle masses agree. Its
sign `d(-H dx1)=k dx1 wedge dy1` is correct. The two currents have distinct
values at y=5/32 but equal cohomology class.

The finite-regularity construction does not call the source's Ricci-flat
metric/collapse theorem, does not compute a metric, and does not manufacture
an algebraic cycle. Those nonclaims are necessary and correctly preserved.
No correction is needed for the current receiver.

## Validation and bounded verdict

Independently ran

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory326_wave41.py -v

All **13 tests passed** (0.081s). Direct SymPy reconstruction separately
returned constant Jacobian 1/2, the three-point collision, both quartic
residuals zero, and the fibre-variable determinant -2. The failed preliminary
`sage -python` invocation was only an unavailable CLI flag; the successful
checks used `sage -c` and exact SymPy arithmetic.

Advisory verdict: the three stated finite receivers pass this independent
mathematical/arithmetic review, subject to the two publication precisions
above (auxiliary-cubic wording and the actual fibre-variable etaleness
determinant). No broad benchmark discharge or automatic promotion follows.
The startling marked-root consequence deserves explicit mathematical scope,
not either acceptance by source reputation or suppression by prior belief.

## Final amendment acceptance and refreshed pins

The lane owner applied all three requested scope/receipt refinements:
the map is explicitly three-variable with coordinate degrees (7,6,4); the
literal Jacobian-conjecture implication is acknowledged while source/global
promotion remains quarantined; and the independently computed fibre-variable
determinant -2 is now distinguished from the chart-smoothness determinant +2
in code, tests, documentation, and evidence. I inspected those final changes
and checked the byte hashes. They resolve the findings above.

Final reviewed SHA256 pins:

    apoly/theory326_wave41.py:
      6e7900aa54e8a6c9b049bc5fd2d419a808d0a87c6a1a1b46eefbba7f9ad18612
    apoly/test_theory326_wave41.py:
      3dda9311e219ec9841258ad60d0d0027576b14ae2d1d13078747368710712252
    theory326-wave41-native.md:
      22998e9e18baf6715a774b3eac009554f00e81ed94c340fbc978f6b8b1ac8b73
    theory326-wave41-evidence.json:
      4a293d5947f908609ce0895e0e2dea20af76737b7af9d166256564e8a266a7f2

The owner reports all 13 amended tests passing. My independent 13-test run
and separate symbolic reconstructions above precede this narrow amendment;
I did not rerun suites after the integrator requested waiting for installed
runtime configuration. Final campaign execution is the integrator's receipt.
The review verdict is now **accepted at the stated finite/receiver-local
scope**, with no unresolved implementation or proof correction identified.
