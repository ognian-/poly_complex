# Work 648 — Algebraic inertia becomes ramification

The inertia frontier now has a genuine algebraic laboratory.  Let
\(\mu_m\) act on \(\mathbb A^1_k\) with weight \(w\).  Put

\[
g=\gcd(m,w),\qquad r=m/g.
\]

The invariant ring and coarse quotient are

\[
k[t]^{\mu_m}=k[t^r],
\qquad u=t^r.
\]

The quotient stack has generic inertia \(\mu_g\) and inertia \(\mu_m\) at
the origin.  Unlike the earlier finite CRT and Gram tables, this is an
actual algebraic groupoid with a coarse moduli map.

Its relative cotangent complex is the hypersurface complex

\[
\boxed{
L_{k[t]/k[u]}
\simeq
[,B\xrightarrow{r t^{r-1}}B\,dt,].}
\]

When \(\operatorname{char}k\nmid r\), the map is generically étale and

\[
\operatorname{length}_0 H_0(L)=r-1.
\]

The intrinsic ramification divisor is therefore

\[
\boxed{R=(r-1)[0].}
\]

This is the ramification structure that inertia alone could only suggest.

Characteristic dividing \(r\) gives a decisive boundary: the cotangent
differential vanishes, \(H_{-1}\) persists, and the tame finite-length
divisor formula is invalid.  The finite panel also distinguishes group-scheme
length from geometric stabilizer points; \(\mu_m\) may be nonreduced.

Origin inertia alone does not determine multiplicity.  Different weights of
the same \(\mu_m\) action have the same origin stabilizer but different
generic inertia, effective degree, and cotangent length.  Ramification needs
the morphism and its deformation complex, not just an orbit-size jump.

The construction follows the quotient-inertia and cotangent-complex
interfaces of the [Stacks Project](https://stacks.math.columbia.edu/tag/06PA)
and its [hypersurface presentation](https://stacks.math.columbia.edu/tag/07YI).
The exact 112-case panel is in
[`apoly/algebraic_inertia_cotangent.py`](apoly/algebraic_inertia_cotangent.py),
with evidence in
[`evidence/algebraic-inertia-cotangent-v1.json`](evidence/algebraic-inertia-cotangent-v1.json).

This promotes ramification only for the constructed algebraic family.  CRT
and arithmetic Gram inertia remain groupoid analogues until comparable
moduli maps and cotangent multiplicities are supplied.

> **Freeze evidence, not ontology.**
