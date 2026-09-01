# Work 635 — Finite torsor path integrals and character sectors

Work 635 gives path integration a precise, deliberately modest role in the
unified theory:

\[
\boxed{\text{a finite path integral is fibrewise pushforward of a supplied weight}.}
\]

Fourier sectors can expose variation of that weight along a residual torsor.
They cannot create a natural action functional or a new invariant where none
has been supplied.

## Exact Fourier calculus on a torsor

Let (T) be a torsor under a finite abelian group (K), choose an origin, and
let (w:T\to\mathbb C).  For a character (\chi\in\widehat K), put

\[
 \widehat w(\chi)=\sum_{t\in T}w(t)\overline{\chi(t)}.
\tag{PI.1}
\]

Changing the origin by (a\in K) gives

\[
 \widehat w_{,o+a}(\chi)=\chi(a)\widehat w_o(\chi).
\tag{PI.2}
\]

Thus the trivial coefficient is an unframed scalar, whereas each nontrivial
coefficient is naturally a covariant character line.  A linear torsor
automorphism permutes those lines, and a translation supplies the phase.
This is exactly the affine groupoid behavior isolated in Work 634.

Finite Fourier inversion yields two useful equivalences:

\[
 \widehat w(\chi)=0\text{ for all }\chi\ne1
 \quad\Longleftrightarrow\quad
 w\text{ is constant},
\tag{PI.3}
\]

and, for (H\le K),

\[
 w\text{ is constant on }H\text{-orbits}
 \quad\Longleftrightarrow\quad
 \operatorname{supp}\widehat w\subseteq H^\perp.
\tag{PI.4}
\]

So the nontrivial sectors measure exactly the failure of a weight to descend
through a fibre quotient.

## Fibre integration and the nested fold

For a finite quotient (q:T\to B), define

\[
 (q_!w)(b)=\sum_{q(t)=b}w(t).
\]

If every fibre is a (K)-torsor, then

\[
 q_!q^*v=|K|v.
\tag{PI.5}
\]

For composable finite quotients, pushforward obeys Fubini:

\[
 (r\circ q)_!=r_!q_!.
\tag{PI.6}
\]

This is the path-integral form of the nested fold.  Refining a complex into
intermediate fibres and integrating in stages gives the same total as folding
the composite fibre at once, provided the same weight and finite measure are
used.

Cyclic convolution supplies the conditional dynamics bridge:

\[
 \widehat{f*g}(\chi)=\widehat f(\chi)\widehat g(\chi).
\tag{PI.7}
\]

Hence a translation-invariant transfer kernel diagonalizes in the same
character sectors.  A genuine transfer-operator or dynamical interpretation
still requires a model to supply that kernel.

## Exact bounded evidence

All calculations are performed in

\[
 \mathbb Z[\zeta_n]=\mathbb Z[x]/\Phi_n(x),
\]

not with floating approximations.  The frozen grammar covers every cyclic
order (2\le n\le12), all 8,188 binary weights for the constancy and subgroup
tests, and every delta-function basis pair for the bilinear laws.  It checks:

~~~text
cyclic orders                         11
binary weights                     8,188
subgroup/annihilator checks       90,112
origin and automorphism checks     9,531
convolution basis checks           6,083
~~~

Every test passes, as do all finite quotient and nested-pushforward controls.
The finite census supports the formulas but is not their proof; the formulas
are the standard finite Fourier and sum-over-fibres identities.

## Consequences for the lineages

- **ETP.** Uniformly summing the (H_2)-torsor counts proof classes.  In the
  Work 631 control the trivial-sector masses are (2) and (1).  Every
  nontrivial sector cancels unless an additional proof-sensitive action is
  supplied.

- **EML.** The nested outer exponential is genuinely constant on the full
  logarithm deck torsor.  Normalized fibre integration therefore returns
  (\exp(e^x)/y), and all nontrivial branch sectors vanish.  This is an exact
  descent statement, not an approximation by a finite branch set.

- **(X_A).** The three (N=12) controls have residual pinch torsors of order
  (12).  Their uniform trivial sector has mass (12), while nontrivial
  uniform sectors cancel.  No natural topological action functional is
  currently known, so this does not turn the torsor into a new invariant.

- **Fold/dynamics.** If a future dynamic model supplies a convolution or
  transfer kernel on an alternative fibre, characters simultaneously expose
  its spectral modes and the descent defect.  The bridge is exact and
  conditional.

## Verdict

Path integration strengthens the fold and fibre calculus, but with a useful
negative boundary:

\[
\boxed{\text{integration aggregates information; it does not manufacture it}.}
\]

A nonzero character sector certifies a supplied weight varies along the
fibre.  A zero sector may mean the semantics already descended.  The next
search should therefore look for independently justified weights—cup
products, actions, energies, indices, or transfer kernels—rather than choosing
one merely to make a sector nonzero.

The executable certificate is
[`apoly/finite_torsor_path_integral.py`](apoly/finite_torsor_path_integral.py),
with frozen evidence in
[`evidence/finite-torsor-path-integral-v1.json`](evidence/finite-torsor-path-integral-v1.json).

> **Freeze evidence, not ontology.**

