# Work 809 — EML branching and ETP filling share one winding witness

Status: complete. Date: 2026-09-02.

[apoly/EML_ETP_branch_coherence.py](apoly/EML_ETP_branch_coherence.py)
tracks logarithm continuation through the EML gate and three typed ETP
representations. Canonical evidence is in
[evidence/EML-ETP-branch-coherence-v1.json](evidence/EML-ETP-branch-coherence-v1.json).

## One based witness, several lossy images

For

\[
E(x,y)=e^x-\log y,
\]

continuing `y` through winding `w` changes the value by

\[
E_w-E_0=-2\pi i w.
\]

The integer winding is the recoverable witness. Its images behave
differently:

- additive logarithm transport retains `w` and fills only at `w=0`;
- exponentiation sends every integer deck shift to the identity;
- a rational-power macro sends it to `exp(2 pi i p w/q)` and fills exactly
  when `q/gcd(p,q)` divides `w`.

All 1,925 rational-power panels agree with the arithmetic gate. Thus an ETP
higher cell is valid only relative to the selected representation of the
same branch witness.

## A branch-sensitive value with branch-insensitive descendants

On 112 guarded analytic panels,

\[
\boxed{\exp(E(x,y))=\frac{\exp(e^x)}{y}},\qquad y\ne0,
\]

is independent of the logarithm branch. The first derivative is also branch
independent because the residual is constant. Therefore value, exponential
readout, and jet observers have different faithfulness even inside one EML
macro. The chart must retain the winding residual when passing to either
lossy descendant.

The zero input is rejected before evaluation; branch invariance never erases
the domain guard.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import EML_ETP_branch_coherence as m; print(m.self_check())'
```

Archive SHA-256:
`1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c`.
Report digest:
`fb107d2323f1bab61e61bc43860ca7060fafcfa2e05e99eb3fd54a67f9c3efae`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
