# Ramified formal-relation tower theorem

Status: proved for $\mathbb Q[[t]]\to\mathbb Q[[s]]$, $t\mapsto s^e$.
Date: 2026-09-05.

Substitution defines a pro-map

\[
\mathbb Q[t]/(t^{\lfloor N/e\rfloor+1})
\longrightarrow \mathbb Q[s]/(s^{N+1}),
\qquad t\longmapsto s^e.
\tag{1}
\]

These maps commute with every bonding map.  The floor in (1) is part of the
type: target level $N$ does not require a source coefficient whose substituted
degree exceeds $N$.

For nonzero $f-g$,

\[
\operatorname{ord}_s(f(s^e)-g(s^e))
=e\operatorname{ord}_t(f-g).
\tag{2}
\]

Accordingly, the singular-star perturbation first seen at degree $k$ is first
seen after base change at degree $ek$, with its leading coefficient $1/4$
unchanged.  A principal Fitting ideal obeys the parallel law

\[
(t^d)\,\mathbb Q[[s]]=(s^{ed}).
\tag{3}
\]

Thus flat projective position and contact depth are different coordinates:
the former is preserved, the latter scales.  This is a formal base-change
statement.  It neither chooses analytic branches nor identifies formal
substitution with analytic continuation.

> **Freeze evidence, not ontology.**
