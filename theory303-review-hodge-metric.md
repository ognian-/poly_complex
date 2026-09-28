# Theory303 independent Hodge/metric review

Advisory verdict: pass in the stated receivers, with two output-contract
clarifications resolved by the integrator before the final review pin.
Automatic promotions = 0; no code or authoritative atlas edits by this role.

## Hodge Gram and projector

Read theory303-hodge.md, its implementation and tests, the inherited literal
seed equations/support calculations, and the primary-source passages recorded
in theory303-corpus. The factored kernel average and half-turn correctly
select exactly the unit orbit for \(d=2,4,8\). The graph expression is an actual
self-transpose rational Chow idempotent; its expansion need not be small.

The determinant volume character, complementary seed coefficients, source
intersection sign, and denominator are consistent. The Ramanujan sum gives
zero off-diagonal Gram entries for the first \(\phi(d)\) translates. The
nonzero diagonal gives cohomological and Chow independence; the cyclic group
algebra quotient supplies the matching upper bound on this cyclic module.

The rank-one cycle projector satisfies \(q^2=q\) directly in Chow. Exact
fixedness of the cycles and self-transposition give \(eq=qe=q\). Therefore
\(D=e-q\) is an exact idempotent, and multiplicity one plus complete Gram rank
makes its Betti realization zero. The matched established GP-v1 source
premises — Fermat finite-dimensionality and nilpotence — then give \(D=0\).
This last step is source-authorized, not computed by Python. The resulting
Tate decomposition concerns only the selected Hodge-orbit summand.

Eight repository Hodge tests passed. A separate exact calculation multiplied
the actual seed-support coefficients at each addressed unit character and
summed translation phases in \(\mathbb Q[z]/(z^4+1)\), checking every Gram
entry in nine examples: point orbits of ranks 1,2,4; both exceptional seeds;
coordinate-permuted seeds; a mixed surface/point join; and a four-point-block
join. Their diagonal entries were respectively
\(1/8,1/4,1/2,-16,-16,32,32,16,-1/2\).

Two review findings were resolved:

- Pairings recover \(p_O(h)\), not necessarily \(h\). Adding polarization or
  another orthogonal orbit preserves the supplied pairings. The output now
  requires known orbit membership for whole-class equality.
- The output now explicitly identifies \(\tau\) as pullback by the diagonal
  generator at the recorded pivot, using the fixed primitive eighth root.

No all-Chow basis, integral saturation, arbitrary period rationality test, or
general Hodge theorem follows.

## Metric stability and probe design

Read theory303-metric.md, its code and tests, and the actual native response
formula. The cancellation \(\sum A_i=0\), denominator comparison, and
\(4t\le(1+t)^2\) prove the uniform bound on the entire negative real axis.
An independent rational calculation recovered \(199/196\) and the fixed
geometry distance \(3/7\). Thus any inverse Lipschitz constant for this family
and this norm must satisfy \(L\ge84/(199\epsilon)\).

For equal stiffness and consecutive positive codes, the last adjacent pole
gap is the minimum. Its derivative has numerator
\(a[1-m(m-1)\epsilon^2]\), and the endpoint limits vanish. This proves the
unique global optimum stated in the paper; minimizing the reciprocal-gap
denominator by AM-GM is an independent proof.

Four repository metric tests passed, and a symbolic all-\(m\) derivative
identity was independently verified. A hostile unequal-stiffness example
\((a_1,a_2)=(1,2)\), codes \((1,2)\), has gap
\(1/[(1+\epsilon)(1+2\epsilon)]\), strictly decreasing. It confirms why equal
stiffness is essential, not a missing extension. Frequencies approaching
positive poles, noisy extraction, unequal stiffnesses and total experimental
cost remain explicitly outside scope. Algebraic optimal probes do not widen
the older rational literal services.

## Reproducibility and authority

Tests used the audited glibc-local-run wrapper, apoly-audit4 Python 3.11.15 and
SymPy 1.14.0, with absolute test paths and bytecode writes disabled.
The JSON companion records all reviewed file hashes, exact checks, resolved
findings and bounds. The original Kimura and GP02 proofs were not replayed;
the pinned GP-v1 matching theorem statements were read. That is an honest
source-authorized premise, not a conjectural missing assumption.

No blocking finding remains in these two reviewed lanes. Compact boundary
geometry is a separate lane and is not certified by this packet.
