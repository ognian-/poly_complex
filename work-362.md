# Work 362 — Cotangent and Trace Naturality

Status: complete. Date: 2026-08-29.

Trace/residue passes the first demanding naturality test. For every
`2<=a,b<=7`, the tower

```text
u=t^a,  t=s^b
```

has a literal short exact cotangent sequence

```text
0 -> B/(s^(b(a-1))) --b s^(b-1)--> B/(s^(ab-1))
  -> B/(s^(b-1)) -> 0.
```

All thirty-six sparse sequences are exact. In the same panels, derivative
coefficients and orders obey the chain rule, trace of `1` composes through the
intermediate algebra, and different transitivity gives

```text
ab-1=(b-1)+b(a-1).
```

Thus cotangent, Jacobian, trace, and conductor form four commuting tower
faces, not merely four equal lengths.

Ninety-six Artin–Schreier base-change shadows and thirty successive changes
remain exact after `p`-reduction. They still supply no literal wild
cotangent- or trace-base-change map. Tower naturality is promoted; general
wild naturality is not.

```text
report  Coh_poly/work362-jacobian-trace-naturality/v1
digest  f1d24c8fd0433da69ef120b1fc0d4bc187ae520f623f36e853c347a311bb9164
source  efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234
```

> **Freeze evidence, not ontology.**
