# Theory316 — integral metric transport and the missing Schur congruence

Let A be Theory315's positive matrix on Z3. For V in GL3(Z), use x=Vy,
A'=V^tAV and b'=bV. This bijection takes the entire fibre b'x=n onto bx=n,
preserves energy, and transports ALL minimizers, not just a selected one.
The continuous minimizer changes to V^-1 v. Consequently its denominator
period is unchanged: pV^-1v integral iff pv integral. The entire periodic
correction is unchanged as well. These assertions follow from an actual
integral bijection, not equality of determinants, ranks or real spectra.

The bounded receiver supplies literal V,b,n, verifies det V=+-1 and all
early bit guards, invokes the necessary native primitive-port constructor,
then reconstructs the new metric, port and minimizers. It covers arbitrary
bounded unimodular basis changes of the fixed form, not all positive forms.
V=diag(2,1,1) is a hostile rationally invertible map: it loses (1,0,0) and
cannot masquerade as an integral basis change.

Now eliminate the first coordinate x0, retaining y=(x1,x2). Completion of
the square is an exact identity:

    x^t A x = y^t S y + 48 (x0-(x1-x2)/3)^2,
    S = (1/3) [[44,-14],[-14,59]].

Over R the second summand vanishes. Over Z the minimum is instead

    E(y)=y^t S y + c(y),
    c(y)=0 if x1-x2=0 mod3, and16/3 otherwise.

The zero-correction lattice has index3, with columns(1,1),(0,3).
This is a small explicit instance where Schur elimination preserves the
continuous metric but forgets an arithmetic incidence channel. The pair
(S, class(x1-x2 mod3)) is sufficient for the exact minimum, while S alone
is not. The apparent fractional value cancels appropriately in E(y), which
is integral. All minimizing x0 are retained by nearest-integer enumeration;
for this denominator3 there are no half-integer ties.

Generally for an integral block a>0,B,C with one eliminated coordinate,

    min_(z in Z) (az^2+2zBy+y^tCy)
      = y^t(C-B^tB/a)y + a dist(-By/a,Z)^2.

The congruence By mod a, not merely the real Schur matrix, is the missing
fold residual. After a unimodular change, an arbitrary split may require a
different congruence presentation; the metric-plus-embedded-lattice object,
not a fixed coordinate residue label, transports functorially.

This couples Work2's permitted integral reconstruction, factorization's
elimination and metric response without identifying their types. It remains
distinct from the64-coordinate octonionic law space. There is no asserted
spectral flow or native algebraic-cycle producer from a Schur complement.
