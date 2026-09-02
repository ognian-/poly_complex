# Work 875 — Clean-room reconstruction promotes two cross-line laws

Status: complete. Date: 2026-09-02.

The independent checker is
[apoly/curved_metric_cleanroom_reconstruction.py](apoly/curved_metric_cleanroom_reconstruction.py),
with canonical evidence in
[evidence/curved-metric-cleanroom-reconstruction-v1.json](evidence/curved-metric-cleanroom-reconstruction-v1.json).

## All requests reconstructed

All eleven Work 874 requests were unblinded and rebuilt from primary
definitions using fresh arithmetic, matrix, gauge, path-algebra, and finite
field fixtures.  None uses the search score as evidence.  Eighteen withheld
attacks are all caught by typed guards.

Eight requests reconstruct exact conditional/finite laws, two remain scoped,
and one is ill-typed as searched: contragredient gauge scaling needs a unit
or a nonzero field scalar, not merely a nonzero divisor.  The repaired law
passes fresh rational panels.  The review also repaired Work 874's purely
representational bug that split each information-loss sentence into
characters; no candidate, score, or mathematical outcome changed.  Two
requests reveal useful cross-line statements.

## BPS-deficit factorization

For a positive mass measure, put

\[
M=m(\mu),\qquad r=|Z(\mu)|,\qquad\Delta=M-r.
\]

Then the Work 861 phase energy factors as

\[
\boxed{E_{\rm ph}=M^2-r^2=\Delta(M+r).}
\]

The factorization by itself is only a normal form, not a new invariant.  Its
value is that the two anonymous families have a literal common source.  For
an exact triangle

\[
A\longrightarrow B\longrightarrow C\longrightarrow A[1],
\]

put

\[
M=m(A)+m(C),\quad b=m(B),\quad z=|Z(B)|,\quad \tau=M-b.
\]

The boundary and middle BPS deficits obey the exact decomposition

\[
\boxed{M-z=\tau+(b-z)},
\]

and their phase energies obey

\[
\boxed{E_{\partial}-E_B=(M-b)(M+b)=\tau(M+b).}
\]

Thus the HN mass triangle inequality becomes phase-energy monotonicity.  If
the middle object is semistable, `b=z`, so the boundary BPS gap is exactly
the triangle deficit.  All 1,771 integer panels satisfying `0<=z<=b<=M`
verify both identities.

For the Work 868 witness `W_q`,

\[
(M,r,\Delta,E)=(2q+1,1,2q,4q(q+1)).
\]

It is realized, not merely numerically matched, by the projection triangle

\[
k^{q+1}\longrightarrow k\longrightarrow k^q[1]
\longrightarrow k^{q+1}[1].
\]

Its triangle deficit is `2q` and its energy drop is `4q(q+1)`.  This is the
earned adapter joining mass measures, guarded attachments, categorical
witness optimization, and factorization.  It does not recover the extension
class, phase support, or framed lift.

## Total-cofiber Euler receipt

For heart objects in a stable carrier with a t-structure and any map
`A plus B -> E`,

\[
T=\operatorname{cofib}(A\oplus B\to E)
\quad\Longrightarrow\quad
\boxed{[T]=[E]-[A]-[B]\text{ in }K_0.}
\]

Here `H^-1(T)=ker(f)` and `H^0(T)=coker(f)`.  For finite-dimensional
subobject inclusions this becomes

\[
\boxed{
\dim H^{-1}(T)-\dim H^0(T)
=\dim A+\dim B-\dim E.}
\]

All 4,774 pairs of subspaces of `F_2^n`, `1<=n<=4`, verify the formula.
Many distinct attachments share the same dimensions, so the Euler receipt is
an exact nested/relative-fold observer, not an attachment classifier.  The
actual quotient maps, connecting class, and bicartesian inverse remain part
of the typed witness.  In the absence of a t-structure only the `K_0` identity
survives; for general derived inputs one must use the full alternating Euler
sum.

These two laws will enter the formal spine in Work 876.  Spectral-network,
global fibration, and general categorical Kähler claims remain outside the
promotion path.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m curved_metric_cleanroom_reconstruction
```

Archive SHA-256:
`45b6d3de535332c2b565f00372f15378cfbbf41894f529156571a28599d1355c`.
Report digest:
`cb8534e46a672d3fc60470c57d64cd37ae5361c7a87cad587bbc675dac661c45`.
No historical Work was replayed.

> **Freeze evidence, not ontology.**
