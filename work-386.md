# Work 386 — Explicit Higher-Residue Series

Status: complete. Date: 2026-08-29.

The campaign has crossed the former leading-term boundary.  The
local-cohomology formula of Kim–Kim (`arXiv:2304.11678v2`, Theorem 4.4) is now
implemented coefficientwise for

```text
f_lambda = x^3+y^4+lambda*x^2*y^2.
```

Formal inverses of `f_x` and `f_y` are expanded in the Čech Laurent chart,
and the commuting recursions

```text
a_0 = -h/f_j,
a_k = (1/f_j) partial_j(a_(k-1))
```

construct every requested rational `(lambda,u)` coefficient.  A six-by-six
pairing window through `lambda^8` and `u^2` contains nonzero leading, odd,
even, and mixed coefficients.  All 27 coefficient matrices satisfy the
required parity symmetry: the coefficient of `u^k` is symmetric for even
`k` and skew for odd `k`.  The involution `u -> -u` translating the paper's
`-df+u d` convention to Work 372's `df+u d` is explicit.

At `(lambda,u)=(0,0)` the matrix is exactly the Work-374 `E6` residue
anti-diagonal with unit `1/12`; hence it is formally nondegenerate.  This is a
normalization check, not a new choice.

A useful negative discovery prevents a false promotion.  Applying the base
residue directly to Work 385's corrected product reduction agrees at the
undeformed leading coefficient but differs on 19 of 36 bounded basis-pair
series.  Twisted quotient reduction is therefore not itself the
higher-residue pairing: local-cohomology dualization is essential.

The exact `(8,2)` matrix is not called a completed matrix.  The local code is
an all-order formal constructor—each requested coefficient is a finite exact
calculation—with no analytic convergence claim.  Work 392 will test whether
that constructor scales as a symbolic family before final promotion.

```text
report  Coh_poly/work386-explicit-higher-residue-series/v1
digest  2953ffdbddbad2dddc053230f995157e9546490b7236aa02be4fcdaa697943b7
source  9e72b4acce72108f9e68895d5bf4d251e6dbc528055e29b509898578bbb7108c
```

> **Freeze evidence, not ontology.**
