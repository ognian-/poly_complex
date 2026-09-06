# Normalized section-curvature theorem

Status: proved for identity-on-objects surjective linear functors. Date:
2026-09-06.

## Typed setting

Let \(R\) be a commutative ring and let

\[
 q:\mathcal E\longrightarrow\mathcal B
\]

be an identity-on-objects, surjective \(R\)-linear functor.  Its kernel
\(I=\ker q\) is a two-sided ideal family: if \(\xi\in I(X,Y)\), then
composing it on either side by a lift in \(\mathcal E\) remains vertical.
Choose \(R\)-linear sections

\[
 s_{X,Y}:\mathcal B(X,Y)\longrightarrow\mathcal E(X,Y),
 \qquad q s=\operatorname{id},
\]

normalized by \(s(1_X)=1_X\).  For composable \(f,g\), put

\[
 \kappa_s(g,f)=s(g)s(f)-s(gf).
\tag{SC.1}
\]

The value lies in the specifically typed group \(I(X,Z)\).  It is not a
scalar shared by all pairs.

## Theorem

For every normalized section:

1. \(q\kappa_s(g,f)=0\), so curvature is vertical;
2. \(\kappa_s(1,f)=\kappa_s(f,1)=0\);
3. \(\kappa_s=0\) exactly when \(s\) is a functor; and
4. every composable triple satisfies

\[
 \boxed{
 \kappa_s(hg,f)+\kappa_s(h,g)s(f)
 =\kappa_s(h,gf)+s(h)\kappa_s(g,f).}
\tag{SC.2}
\]

Equation (SC.2) is the forced associativity, or Bianchi, cell.  It says that
the two parenthesizations of three lifted arrows have the same total vertical
defect.  It does not say that either defect vanishes.

## Proof

Applying \(q\) to (SC.1) gives \(gf-gf=0\); normalization gives the two unit
claims.  Vanishing of (SC.1) is literally preservation of binary
composition, and identities are already preserved, proving the third claim.

For the last claim, expand associativity in \(\mathcal E\):

\[
 (s(h)s(g))s(f)=s(h)(s(g)s(f)).
\]

Replacing each adjacent product by \(s\) of the composite plus its curvature
gives

\[
 s(hgf)+\kappa_s(hg,f)+\kappa_s(h,g)s(f)
 =s(hgf)+\kappa_s(h,gf)+s(h)\kappa_s(g,f),
\]

which is (SC.2).  No commutativity or square-zero assumption is used.

## Exact finite witness

Take

\[
 \mathcal E=\mathbb Q[t]/(t^4),\qquad
 \mathcal B=\mathbb Q[t]/(t^2),
\]

with truncation \(q\) and the coefficientwise section of degrees zero and
one.  Then

\[
 \kappa_s(t,t)=t^2\ne0.
\]

The executable artifact checks verticality on all 625 ordered pairs and
(SC.2) on all 15,625 triples whose two coefficients lie in
\(\{-2,-1,0,1,2\}\).  Many Bianchi panels have nonzero terms, so the test is
not a zero-curvature tautology.

## Boundary

The theorem has not yet assigned a section-independent coefficient action.
Whiskering by \(s\) may itself fail to compose, and changing \(s\) has a
quadratic term when \(I^2\ne0\).  Those are the next ranks of the campaign;
(SC.2) alone licenses neither an ordinary cohomology class nor a filler.

> **Freeze evidence, not ontology.**
