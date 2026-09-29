# Theory325 — independent geometric spectral review

Role: receiver-local mathematical skeptic, independent of the specialization
construction. Review occurred after the blind packets were frozen. No root
artifact was edited. `automatic_promotions=0`.

Verdict: **no mathematical correction required in the reviewed scope**.
The finite-etale cover supplies its metric and normalized Haar trace; the
no-gap logarithmic modulus is proved analytically, not sampled. The moving
finite-cover hostile changes trace measure and does not contradict it.

## Pinned scope

| Artifact | SHA256 |
|---|---|
| `theory325-specialization.md` | `4ed7b62765fbd923d5c5f9a302ce77da1b8f809ac61f2b756c10b4edc9de15e6` |
| `apoly/theory325_specialization.py` | `1cb019b3ea83239ad51877a19ddfafb681fd8a87536c0a41be27176958d410c7` |
| `apoly/test_theory325_specialization.py` | `da557b76f717ee7e403c9aa90b8d39311d3b98df50491df8de42377742fd4aa8` |
| `theory325-specialization.json` | `e13e57bcb5a74024a694cbcc115e7c94a3220a4253f7471f07d5d9d5135bff2a` |
| `theory214-circle-trace-measure.md` | `57fe63242fb17f10bd8cfa3c8c1408321ed4f99761660dfe1fbe2342aa5dcb3a` |
| `theory200-circle-logdet.md` | `8163d5a65d68d3d151ed03e7845ac876bd4df2e78ef414785ebcd77180ca195f` |

Direct dependencies inspected were the rational parser and matrix helpers in
`apoly/theory323_specialization.py` and determinant/rank helpers in
`apoly/theory324_specialization.py`. The prior circle records were consulted
only to verify that the r=1 arcsine/logarithmic statements remain inherited;
no old computations or corpus material were replayed.

## Independent derivation checks

1. In `Q[r,r^-1,z,z^-1][x]/(x^n-r^n z)`, the monic relation proves finite
   freeness, x is a unit, and n is a unit. Hence the relative differential
   relation has invertible derivative `n x^(n-1)`, proving etaleness.
   The involution sends the defining relation to its zero multiple and
   squares to identity. On the real/unit-circle locus it becomes ordinary
   conjugation at every root. Distinct roots prove positivity, and averaging
   their powers annihilates off-diagonal Gram entries. The displayed
   `diag(r^(2i))` and balancing map follow without an asserted metric input.

2. The balanced cyclic shift has unit modulus corner z. Its eigenvalues
   are the n roots of z, so multiplication by x is normal in the supplied
   metric. A root-label permutation is unitary, preserving the Hilbert
   bundle and normalized trace without giving global individual labels.
   The monomial comparison constants depend on n; the text correctly does
   not assert degree-uniform constants for that basis.

3. Splitting the angle circle into n root arcs gives a Jacobian factor
   `1/n` per inverse branch, exactly canceled by combining the normalized
   root average with all branches. This proves the stated Haar
   disintegration and its iterated-cover compatibility. The normalized
   spectral measure is therefore the pushforward by
   `(r-1)^2+4r sin^2(theta/2)`, not by a finite point-fibre counting measure.

4. Its CDF inside the support is `2 asin(sqrt(q))/pi`, where
   `q=(lambda-(r-1)^2)/(4r)`. At r=1 the zero set has Haar measure zero;
   small positive arcs nevertheless preclude closed range. This supports
   both zero reduced-homology trace and failure of closed range. Point
   fibre kernel trace `1/n` at `(r,z)=(1,1)` is not a diffuse atom.

5. For `0<lambda<1`, r in `[1/2,2]`, the CDF is at most `sqrt(lambda)`.
   For the logarithmic tail, Stieltjes integration by parts gives
   `(-log delta)N(delta)+integral_0^delta N(lambda)/lambda d lambda`;
   its zero boundary term vanishes by the same square-root bound. This
   proves `sqrt(delta)(|log delta|+2)` uniformly in r and n. The upper
   bound 9 controls the other tail. Weak convergence and this modulus
   justify the logarithmic limit at r=1; weak convergence alone would not.

6. For r<1 the logarithm series is absolutely summable in Fourier modes
   and has zero mean. Factoring out r handles r>1. The verified tail
   modulus supplies r=1, yielding the stated `2 log max(1,r)` for the
   Laplacian and half that value for the absolute multiplier. Its cusp
   does not force a kernel jump. The heat Fourier expansion has the
   required absolute convergence and the `I0(2hr)` argument is correct.

7. In the moving finite-cover example,
   `r_n^n-1=2^(-n^2)` gives determinant `2^(-2n^2)` exactly and normalized
   logarithm `-2n log 2`. Each matrix is invertible. Uniform radial
   convergence plus root-of-unity Riemann sums proves weak convergence
   and preserves zero-atom convergence. As a direct check of the failed
   tail, concavity gives `r_n-1<=2^(-n^2)/n`, so the root-one atom alone
   has normalized negative logarithm at least
   `2n log 2+2 log(n)/n`. Its loss of uniform integrability is explicit.
   This is not a counterexample to a fixed-operator approximation theorem.

## Exact computation and hostile results

The command `PYTHONPATH=apoly python apoly/test_theory325_specialization.py -v`
passed all 12 focused tests, including its complete accepted degree list
1..12 at four radii and two rational phases. A separate finite check used
the Leibniz permutation determinant, not the production elimination helper,
for 40 cases: n=1..5, r=1/2,1,3/2,2 and z=+/-1. It confirmed
`det L=(1-r^n z)^2` and independently checked every Gram entry. This
supports the finite companion only; the preceding written arguments carry
the continuum and all-degree conclusions.

Unknown atom, point-measure substitution, unnormalized trace, wrong metric,
zero radius, boolean degrees/phases and out-of-range degree guards reject.
The nonrational moving radius is a symbolic all-n hostile, not an accepted
rational input falsely approximated by underflow.

No new benchmark gate is discharged by this review. A benchmark still needs
its own typed geometric/module comparison. No arbitrary deck group,
perfectoid realization, global root labeling, r=0 metric extension, or
finite sampling theorem is supplied. The r=1 circle special-function data
are explicitly inherited; the new geometric metric/trace construction and
uniform radial-tail mechanism remain the legitimate local advances.
