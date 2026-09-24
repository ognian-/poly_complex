# Theory257 — external SR cells and recovered EML correction

`adjudication/theory257/wave-two-review-v2.json` binds 109 selected instances:
86 exact disjoint SR/Koszul instances and 23 old EML response histories. The
first version is preserved; v2 reuses the existing native Taylor evaluator
instead of introducing a duplicate.

The SR argument is genuinely shared mathematics. For disjoint addressed
variables, a subset is a join face exactly when both factor intersections are
faces. Minimal nonfaces therefore split and the face polynomial multiplies.
For the eight source factors, their reduced-subword facets/nonfaces are
independently reconstructed by the earlier kernel. Every selected pair or
triple binds its exact local wedge and global source enumeration; signed
Koszul differentials are expanded twice. Eight higher-family records check
every one of their declared nonempty wedges. This is not ordinary Schubert
factorization, Hochster multiplication or an unguarded direct-sum identification.

The EML source is `N_n(x,y)=exp(x)-Log(A)`, where
`A=exp(x)-log(y)-2*pi*i*n`. Since `dA/dy=-1/y`,

    dy = 1/(y*A)
    dyy = -1/(y²*A) + 1/(y²*A²).

The old `nonlinear_eml_local_system.macro_jet` has the second sign negative.
At `(x,y,n)=(0,1,0)` it returns -2, whereas the actual derivative is 0.
Independent central differences at selected native points agree with the
positive-sign formula (errors below 1e-6). The difference from the old formula
is exactly `2/(y²*A²)`, nonzero on every selected guarded panel.

This is **not a new discovery**: Work2082's
`apoly/nonlinear_eml_higher_jet_tower.py:240` and
`evidence/nonlinear-EML-higher-jet-tower-v1.json` already explicitly supersede
that coordinate, using bivariate formal composition. This audit independently
recovers and binds that historical correction. All 23 old RWT response routes
now retain the successor pointer and an explicit rejection of the uncorrected
coordinate as an actual second derivative. Their source-role verification is
true; mathematical verification of the original full two-jet claim is false.
Order0/1 meaning and the abstract telescoping cocycle remain intact. Telescoping
works for *any* assigned arrays and cannot validate their derivative semantics.

The existing successor `macro_series` is reused on the actual selected points
and source/target/intermediate sheets, checked against the independently
derived formula. Principal local log charts and continuation guards remain;
there is no global scalar section or arbitrary-network conclusion. No old
generator or evidence was changed, and automatic promotions remain zero.

Four tests pass in `apoly/test_theory257_wave_two_kernels.py`, including all
109 applicability checks, the exact hostile, independent finite differences
and a bad-wedge rejection. Shared source reading, derivation and implementation
ran approximately 18:08–18:18 UTC, overlapping the registration pass. This is
batch effort, not 109 measured individual reviews or a random error-rate sample.
