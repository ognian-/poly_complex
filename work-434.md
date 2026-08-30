# Work 434 — The completed curved diagonal bridge

Status: complete. Date: 2026-08-30.

The first corrected map of Work 433 extends to all orders.  Write `i` for the
uncurved Koszul-to-bar inclusion, `h` for its comparison homotopy, `delta_f`
for divided-difference wedge on the Koszul source, and `beta_f` for
alternating curvature insertion on bars.  Recursively define

```text
I_0 = i,
R_n = beta_f I_(n-1) - I_(n-1) delta_f,
I_n = -h R_n.
```

The Work 433 transfer identity gives `pi R_1=0`.  If a Koszul generator has
exterior degree `r`, induction gives

```text
I_n(K^r) subset B_(r+2n).
```

For every `n>=2`, `R_n` therefore has bar degree at least three, while the
Koszul projection is zero above degree two.  Hence all later projected
obstructions vanish by degree rather than by repeated elimination.  The
homotopy identity then closes every coefficient of the chain-map equation.

The exact materialized prefix has term counts

```text
n=0: (1, 1, 1, 2)
n=1: (5, 11, 9, 20)
n=2: (49, 109, 89, 198),
```

with support exactly in degrees `r+2n`, zero projected defects, and zero
equation failures.  The symbolic level has `2^n` colored comparison histories
but need not be materialized.

Consequently `sum t^n I_n` is a formal curved chain map.  More strongly, at
`t=1` it is a literal map into the product over bar lengths: each output
coordinate receives only the adjacent `b` and `beta_f` inputs.  The image is
usually not in the ordinary direct-sum bar complex.  Connes compatibility and
the categorical `HH(End(K))` source remain separate gates.

```text
report  Coh_poly/work434-e6-completed-curved-diagonal-bridge/v1
digest  b051bf343866e3037674cd994dbf772fe453ba99b1ce56f61345c0beffd202e2
```

> **Freeze evidence, not ontology.**
