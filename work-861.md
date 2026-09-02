# Work 861 — Mass measures carry a phase Laplacian

Status: complete. Date: 2026-09-02.

The executable atomic-measure study is
[apoly/mass_measure_phase_energy.py](apoly/mass_measure_phase_energy.py),
with canonical evidence in
[evidence/mass-measure-phase-energy-v1.json](evidence/mass-measure-phase-energy-v1.json).

## Exact derived observer

Condition on a positive finite measure satisfying the paper's proposed laws

\[
m=\int d\mu,
\qquad Z=\int e^{\pi i\phi}\,d\mu(\phi).
\]

Then the derived phase energy is

\[
\boxed{
E_{\rm ph}=m^2-|Z|^2
=\iint\bigl(1-\cos\pi(\phi-\psi)\bigr)
\,d\mu(\phi)d\mu(\psi).}
\]

For atoms `a_i delta_(phi_i)`, this becomes

\[
E_{\rm ph}=4\sum_{i<j}a_i a_j
\sin^2\frac{\pi(\phi_i-\phi_j)}2.
\]

All 6,174 exact half-phase panels verify the identity and nonnegativity.  In
a local unwrapped chart near a common phase, its Hessian is

\[
2\pi^2\bigl(m\operatorname{diag}(a)-aa^T\bigr),
\]

the weighted complete-graph Laplacian.  This is a new bridge from categorical
mass data to the Theory 56 metric line.

## Two strict losses

The measure `delta_0+delta_2` has `m=2`, `Z=2`, and zero phase energy, but
its support contains two literal phases.  Energy sees phase only modulo two;
zero implies literal one-phase support only inside an unwrapped window of
width less than two.

Moreover `delta_0+delta_1` and `delta_(1/2)+delta_(3/2)` have the same
`(m,Z,E_ph)=(2,0,4)` while being different measures.  Hence

\[
\boxed{\mu\;>\;(m,Z,E_{\rm ph}).}
\]

The phase energy is derived here; it is not the paper's proposed flow energy,
and no flow monotonicity is claimed.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m mass_measure_phase_energy
```

All 13 checks pass. Archive SHA-256:
`97825f58e26251f5ca2c558d82cd14290b028b9bc2a1ee6b22882de794f3c2e8`.
Report digest:
`8b072b1b6f220dc7eee9bb3b117fd0ca8c970e721d001f26482f7e5b43fd2b0a`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
