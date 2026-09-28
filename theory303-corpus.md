# Theory303 corpus, adapter, and historical-reopening packet

Status: advisory; automatic promotions = 0. Corpus mirror untouched.
The Theory303 baseline is c2a62969e80ec531fc2897dcd5c573d96896f46e,
and the plan commit is 82638b5a86db90fb3fd135286ac70f306b99a9d5.
This reading began only after the frozen blind packet and committed baseline.

## Primary source and exact normalization

Read the complete intro.tex, s3.tex, and s4.tex members of
1812.03964v5, Roberto Villaflor Loyola, *Periods of Complete Intersection
Algebraic Cycles*. These are archive filenames, not printed section numbers.
The archive SHA-256 is
d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e;
the companion JSON pins every read member and metadata file.

The cycleclass theorem concerns a smooth degree-\(d\) hypersurface \(X\) of
even dimension \(n\), and a middle-dimensional ambient complete intersection
with actual ideal \((f_1,\ldots,f_{n/2+1})\), together with
\(F=\sum f_i g_i\). Its cycle polynomial is
\(P_Z=\det\operatorname{Jac}(f_1,g_1,\ldots,f_{n/2+1},g_{n/2+1})\).
Corollary intform in s4.tex gives
\[
 \delta\cdot\mu=\deg(\delta)\deg(\mu)/d-c(d-1)^{n+2}/d,
 \qquad P_\delta P_\mu=c\det\operatorname{Hess}(F)\pmod{J^F}.
\]

For the standard Fermat octic, let \(N=n+2\) be the **number of homogeneous
variables**, so \(X\subset\mathbb P^{N-1}\). Then
\[
 J^F=(x_i^7),\quad
 \det\operatorname{Hess}(F)=56^N\prod_i x_i^6,\quad
 \langle\delta_{\rm prim},\mu_{\rm prim}\rangle
 =-\frac{\operatorname{top}(P_\delta P_\mu)}{8^{N+1}}.
\]
Here top extracts the coefficient of \(\prod_i x_i^6\). This is the proposed
negative sign and denominator. The full pairing adds
\(\deg(\delta)\deg(\mu)/8\). If \(N\) were used for \(\dim X\), the exponent
would instead be \(N+3\).

The formula uses the cycle determinant polynomial. It must not be transferred
unchanged to an arbitrary residue numerator: the primitive cycle class is
\(-((n/2)!/8)\operatorname{Res}(P_\delta\Omega/F^{n/2+1})^{n/2,n/2}\).
The source's factorial and \(2\pi i\) factors cancel in precisely this
cycle-normalized intersection formula.

An independent sign control is a line on an octic surface. Its normal sequence
has degrees \(2-8=-6\), so its full self-intersection is \(-6\), and its
primitive square is \(-6-1/8=-49/8\). The determinant product has top coefficient
\(49\cdot8^4\), giving exactly \(-49/8\). The opposite sign fails.

## Rational sums, graph variance, and singular joins

The source explicitly treats finite integral sums of CI cycles. Clearing
denominators and using bilinearity extends this to rational sums, including
rational combinations of actual diagonal translates. This gives classes in
\(\operatorname{CH}(X_{\mathbb C})_{\mathbb Q}\); it does not automatically
give descent over the ground field \(\mathbb Q\).

For \(\sigma=\operatorname{diag}(\lambda_i)\), with \(\lambda_i^8=1\),
the actual pushforward cycle has equations \(f_i(\sigma^{-1}x)\), hence
\[
 P_{\sigma_*\delta}(x)=\det(\sigma)^{-1}P_\delta(\sigma^{-1}x).
\]
The pullback formula is
\(P_{\sigma^*\delta}(x)=\det(\sigma)P_\delta(\sigma x)\).
Graph and transposed-graph conventions must remain explicit. Simultaneously
translating both cycles leaves the top pairing unchanged because each
coordinate contributes \(\lambda_i^{-8}=1\). The central scalar in
\(\mu_8\) also acts trivially: its factor is \(t^{-4N}=1\) for even \(N\).

Smoothness of the cycle is not a hypothesis of the source theorem.
Proposition cont works in the parameter locus where \(X\) remains smooth and
the defining equations remain a complete intersection, then reduces the proof
to smooth general members. Thus a singular reduced join is admissible after
checking its actual saturated homogeneous ideal, expected codimension, the
displayed decomposition of \(F\), and degree/multiplicities.

This does not certify a compactified family automatically. Set-theoretic
containment is insufficient; flatness, the boundary fundamental cycle,
regular sequences, and geometric injectivity remain local proof obligations.
The stated theorem is about subvarieties: arbitrary nonreduced boundary
schemes should carry a separate flat-specialization/multiplicity argument,
not be silently included by source proximity.

No full Chow basis, effectivity, integral saturation, integral halves, general
Hodge theorem, or uncalibrated numerical period comparison follows. The source
itself warns that polynomial coordinates do not generally decide rationality.

## Bounded historical reopening: strict residual idempotents

The already mirrored math/0303170v1, Guletskii–Pedrini,
*Finite dimensional motives and the Conjectures of Beilinson and Murre*,
contains a precisely relevant but conditional route. Read the rational
correspondence conventions, finite-dimensionality definition, labels th2 and
prop4, and the theorem statement/initial proof around th5. The archive digest is
67476f06ce073d7871127505e9d07971c3496535c088fc3b7e7412b8b34296fe.

Label th2 states that a homologically trivial endomorphism of a
finite-dimensional rational Chow motive is nilpotent, referring its proof to
Kimura 7.2. Label prop4(iv) states finite-dimensionality for Fermat hypersurfaces,
referring its proof to Guletskii–Pedrini 2002. Those original proofs were not
read in this bounded lane, so neither is imported here as a newly audited
theorem. The broader Chow–Künneth claims also require algebraic Künneth
components and are not used.

The receiver-local conditional construction is small. Suppose an actual
self-adjoint Chow projector \(e\) fixes actual middle cycles \(Z_i\) in Chow,
their exact Gram matrix \(G\) is invertible, and they exhaust the Betti
realization of \(e\). Write \(A\) for their column of Tate-to-\(X\)
correspondences and \(B\) for its transpose. Since \(BA=G\), the correspondence
\[
 q=AG^{-1}B
\]
satisfies \(q^2=q\) and \(eq=qe=q\) in Chow. Consequently \(r=e-q\) is both
idempotent and homologically trivial. **If the finite-dimensionality and
nilpotence inputs are separately accepted**, \(r\) is nilpotent, and
\(r^k=r\) forces \(r=0\). This would split only the named projector block,
not provide a basis of all Chow groups.

The indispensable hostile control is a nonzero square-zero \(2\times2\)
matrix: nilpotent does not mean zero without idempotence. Likewise finite Betti
dimension is not Kimura finite-dimensionality; cohomological fixedness of
\(Z_i\) is not Chow fixedness; and incomplete block coverage does not make
\(e-q\) homologically trivial. No effective nilpotence exponent or integral
conclusion is supplied.

This is a reopening candidate with exact missing hypotheses, not a promotion.
The mirror's 0907.3535v3 metadata was screened but its broader filtration
program was not needed. A metadata hit for orthogonal-Grassmannian local
cohomology in 2609.22960v1 does not prove the current compact family's
flatness; no connection was manufactured.

## Lane receipt

Exact-source, adapter, and historical-surprise roles ran after blind freezing.
The CI intersection normalization is source-verified and independently
reconstructed, subject to its native CI guards. The motivic route remains
conditional/source-scoped, with cited-proof debt. No mirror writes, downloads,
atlas changes, or broad benchmark discharges were made.

## Follow-up source-premise audit

After the integrator reported an exact residual-idempotent proof, the source
premises were rechecked against the actual receiver: the standard smooth
Fermat octic over the complex numbers, with rational Chow correspondences.
Both premises are established theorem statements in the pinned GP-v1 paper:
label prop4(iv) supplies finite-dimensionality and label th2 supplies
nilpotence. They do not assume the general finite-dimensionality conjecture,
nor do they require the extra Kunneth hypotheses of the broader decomposition
corollary. Therefore, once the native projector, Chow fixedness, and full
Betti-block checks pass, the equality e=q can be admitted as a **source-scoped
corollary**, not left open merely because the original proofs were not replayed.
The earlier conditional construction records the receiver hypotheses rather
than a conjectural source premise. Main-agent adjudication is still required.

The bounded original-reference search found no Kimura or GP02 full text in
the mirror. The official [Springer publication record](https://link.springer.com/article/10.1007/s00208-004-0577-3)
confirms Kimura's final paper in Mathematische Annalen 331 (2005), 173-201;
its PDF request returned a subscription preview. No original theorem text
was inspected there, and no paywall was bypassed. GP-v1 cites its older Kimura
preprint as 7.2; that numbering is not silently replaced by a final-publication
number. Exact matching GP-v1 statements are the theorem premises used here;
original-proof reconstruction remains a provenance limit, not a mathematical
conjecture. No new source was mirrored or downloaded to disk.
