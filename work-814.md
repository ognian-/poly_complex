# Work 814 — Clean-room reflection finds a cyclic annihilator bridge

Status: complete. Date: 2026-09-02.

[apoly/ranked_reflection_cleanroom.py](apoly/ranked_reflection_cleanroom.py)
opens the Work 813 coordinate dictionary, but imports none of its search or
campaign modules. Canonical evidence is in
[evidence/ranked-reflection-cleanroom-v1.json](evidence/ranked-reflection-cleanroom-v1.json).

## Eight requests reduce to six semantic classes

All eight opaque candidates survive independent reconstruction. Two pairs
are alternate syntax, leaving six statements organized into four general
bridge families and one bounded symmetry discovery.

The strongest bridge is the cyclic annihilator theorem. If an element has
finite order `r`, then

\[
g^m=1\quad\Longleftrightarrow\quad r\mid m.
\]

For multiplication by `k` on `Z/N`, its kernel has size

\[
\boxed{|\ker(k)|=\gcd(N,k)}.
\]

This one mechanism explains both sides of the earlier coincidence:

- an ETP degree-`k` attachment accepts exactly the characters whose orders
  divide `k`;
- an EML rational-power branch residual fills exactly when the image
  character’s order divides the winding.

Fresh checks cover attachment characters through modulus sixty, rational
root images through denominator sixty, and 6,399 independent kernel counts.
The original integer winding remains more faithful than any one character.

## A new explanation of the gap-weight experiment

The anonymous multiplicative candidate reconstructs as a general sufficient
law. If `w` is a monoid character on the gap monoid, then on a fixed total gap
`sigma`,

\[
w(\delta)w(\eta)=w(\delta+\eta)=w(\sigma).
\]

It therefore factors out of the entire convolution packet:

\[
\sum_{\delta+\eta=\sigma}
w(\delta)w(\eta)B_\delta B_\eta
=w(\sigma)\Omega_\sigma=0.
\]

This retrospectively explains Work 799’s observation: `2^(20 delta)` is a
character on its gap lattice, while `1+delta` is not. Forty-four fresh signed
packets verify the mechanism. The converse is not claimed because a special
complex can have accidental extra cancellations.

## Metric and dynamics consequences

Independent differentiation of

\[
E_k(\theta)=2-2\cos(k\theta)
\]

gives root Hessian `2k^2`; 5,050 fresh roots verify it. This is a useful
metric stiffness of the chosen unit-circle realization, not a topological
invariant.

The two anonymous fold candidates remain distinct. In the fresh 256-panel
enumeration, 16 coefficient systems descend and 32 twisted operators fold.
The extra 16 share an internal sign symmetry. Generally, coefficient descent
is sufficient for conjugated operator descent when an exact fold already
exists; the extra sign sector remains a bounded property of this fixture.

## Review boundary

All ten ablation collisions are reconstructed in their native coordinates,
and all twenty charter attacks are caught. Search scores appear in no proof.
The clean-room result promotes scoped mathematics, not the grammar that made
it visible.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import ranked_reflection_cleanroom as m; print(m.self_check())'
```

Archive SHA-256:
`45151e832444cb79081f6d9dbd0b677e28c9192dfc3c788e142327c5262dfd6a`.
Report digest:
`dd43a6457173f443dd44fdc35635f6dd18c1d640cd5d31c1bdaadfa43c84b1df`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
