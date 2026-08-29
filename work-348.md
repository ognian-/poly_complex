# Work 348 — A Bounded Wild Base-Change Law

Status: complete. Date: 2026-08-29.

This work computes ninety-six monomial pullbacks of

```text
y^p-y=x^m,        gcd(m,p)=1,
x=z^n.
```

The raw exponent `mn` is not always the normalized ramification break. Every
factor of `p` can be removed by an Artin–Schreier translation, so

```text
m' = (mn) / p^v_p(mn),
Swan' = m'(p-1),
Artin' = different' = (m'+1)(p-1).
```

Thirty charged rows refute naïve Swan scaling. Thirty successive panels show
that reduction after two monomial base changes agrees with direct reduction.
Sixteen tame Kummer controls retain the separate gcd/component law from Work
333. This is therefore a real wild base-change discovery, but only for the
declared Artin–Schreier monomial family; no general Herbrand theorem is
claimed.

```text
report  Coh_poly/work348-wild-artin-schreier-base-change/v1
digest  153e1e17e22e25b966249898357384417a938c1220faf1302baffe84c108f11b
source  fa8a05693603f8d7d2848a1a9d472b74ce66fa63e0dfaaf07556981771773db3
```

> **Freeze evidence, not ontology.**
