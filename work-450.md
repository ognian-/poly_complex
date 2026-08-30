# Work 450 — The categorical pairing is exactly minus residue

Status: complete. Date: 2026-08-30.

Work 449 supplies the previously missing genuine cyclic Morita/HKR source.
That makes it possible to finish, rather than guess, the comparison left open
in Work 439.

For a hypersurface in `n` variables, Shklyarov's comparison has constant

```text
c_W = (-1)^(n(n+1)/2).
```

Brown--Walker prove this constant.  Here `n=2`, so `c_W=-1`.  In the
Chung--Kim--Kim/Shklyarov HKR chart used by Work 449,

```text
K_W(I alpha,I beta) = -u^2 K_MF(alpha,beta),
eta_MF(alpha,beta)   = -Res(I(0)alpha,I(0)beta).
```

Consequently the exact categorical Gram matrix on

```text
1, y, y^2, x, xy, xy^2
```

is the negative of the Work 439 Grothendieck residue matrix.  Its six
nonzero entries are `-1/12`, its rank is six, and its determinant is
`-1/2985984`.  The sign does not change nondegeneracy.

Pulling this form through factorial HKR `q` gives the completed-bar formula

```text
eta_bar(c,d) = -Res(q(c),q(d)).
```

On the 1,782-coordinate Work 439 prefix it has rank six and radical of
dimension 1,776.  All positive comparison corrections remain in that
radical, so the six completed cycles have Gram matrix `-G_Res` at every
depth.  On homology the form is nondegenerate.  For the full negative-cyclic
pairing, after transporting the higher residue form through Work 449's
explicit `sigma` chart,

```text
K_bar^cat = -u^(-2) K_W^+.
```

The two numerical adapters must stay separate:

```text
factorial HKR       1/2! normalization       top scalar 1,
unscaled HKR                                  pairing factor +4,
categorical/Mukai   Brown--Walker dimension sign        -1.
```

The sign adapter `sigma(omega*u^r)=(-1)^(deg(omega)+r)omega*u^r` is identity
on top forms at `u=0`; it therefore cannot absorb the categorical minus sign.

The earlier raw-word obstruction was genuine, not an error.  Multiplying its
restricted residue form by `-1` leaves rank two.  The rise to categorical
rank six comes from the Morita quasi-isomorphism and its full homology, not
from reinterpreting the four length-two trace modes.

Primary sources:

- [Shklyarov, *Matrix factorizations and higher residue pairings*](https://arxiv.org/abs/1306.4878), Theorem 1.
- [Brown--Walker, *A proof of a conjecture of Shklyarov*](https://arxiv.org/abs/1909.04088), Theorems 1.8 and 4.41.
- [Polishchuk--Vaintrob, *Chern characters and Hirzebruch–Riemann–Roch formula for matrix factorizations*](https://arxiv.org/abs/1002.2116), Corollary 4.1.3 and Theorem 4.1.4.

```text
report  Coh_poly/work450-e6-categorical-pairing-comparison/v1
digest  ca00f62854d22c2714197a97c23bef2c4ce069f9d8ddc67297a14e3c45376fbd
```

> **Freeze evidence, not ontology.**
