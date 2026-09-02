# Work 862 — Exact-triangle mass sees guarded attachments

Status: complete. Date: 2026-09-02.

The executable stability fixture is
[apoly/exact_triangle_mass_observer.py](apoly/exact_triangle_mass_observer.py),
with canonical evidence in
[evidence/exact-triangle-mass-observer-v1.json](evidence/exact-triangle-mass-observer-v1.json).

## Strict attachment signal

For the `A_2` quiver `1 -> 2`, the nonsplit sequence

\[
0\longrightarrow S_2\longrightarrow P_1\longrightarrow S_1
\longrightarrow0
\]

has nonzero connecting class.  Put `S_2` at phase `0` and `S_1` at phase
`1/2`.  Then `P_1` is stable at the intermediate phase and

\[
\boxed{m(P_1)=\sqrt2<2=m(S_2)+m(S_1).}
\]

The scalar deficit `2-sqrt(2)` detects that a phase-compatible attachment is
present even though the central charge remains additive.

## Exact guards and strict loss

Three adjacent controls restore equality:

- reverse the simple phases, so the nonsplit middle object has two HN
  factors;
- split the extension, so the connecting class vanishes; or
- align the simple phases, so the strict phase gap vanishes.

The strictness theorem therefore contributes only with both its phase and
attachment guards.

In the two-arrow Kronecker quiver, four distinct projective extension
directions have the same central charge, mass, and deficit.  Hence mass is an
attachment observer, not an attachment classifier:

\[
\boxed{\delta\;>\;\text{guarded mass deficit}\;>\;Z.}
\]

This Work instantiates the paper's proved exact-triangle mass theorem; it
does not generalize strictness beyond its hypotheses.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m exact_triangle_mass_observer
```

All 13 checks pass. Archive SHA-256:
`c80999241be72f4b20fc73cc6a684a14aba31e83ebca1b9cf3b4ca2d2c6230af`.
Report digest:
`65edb0ac0ae2f2fb1c25e64eaf630e70ef505530fb0240c738e9012f020d9514`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
