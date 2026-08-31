# Work 497 — the higher-incidence holonomy intersection theorem

Status: complete. Date: 2026-08-31.

## The common-carrier theorem

Let `X` be the main component of the frozen carrier: the one-vertex
presentation core with loops `k,x,y,t` and faces attached along

\[
k,\qquad [x,y],\qquad t^2,
\]

together with the five choice/history whiskers, in their recorded nested
order.  For every group \(\Gamma\), the gauge classes of flat
\(\Gamma\)-transports on `X` have the normal form

\[
\boxed{
\operatorname{Flat}_\Gamma(X)/\operatorname{Gauge}
\cong
\{(A,B,S)\in\Gamma^3:AB=BA,\ S^2=1\}/\Gamma,
}
\]

where \(\Gamma\) acts by simultaneous conjugation.  Equivalently,

\[
\operatorname{Flat}_\Gamma(X)/\operatorname{Gauge}
\cong
\operatorname{Hom}(\mathbb Z^2*\mathbb Z/2,\Gamma)/\Gamma.
\]

This is the sought intersection statement, rather than another adapter
analogy.

### Proof

Choose the main root as frame.  Because the five fold edges form a forest,
there is a unique path from each whisker vertex to its component root.
Recursively choosing the vertex frame to be the ordered inverse path
transport sends every forest edge to the identity.  The ordering is the
recorded choice-then-history ordering; for noncommuting transports it is
load-bearing.

No fold edge occurs in an attaching word, so this gauge fixing neither
changes nor creates a face equation on the core.  The `k` face forces
\(K=1\), the commutator face forces \(ABA^{-1}B^{-1}=1\), and the torsion
face forces \(S^2=1\).  The only residual main-root gauge is simultaneous
conjugation.  Conversely every such triple, with identity whisker
transports, defines a flat local system.  The two constructions are inverse.

Work 493's explicit contraction maps additionally show that, for unit
linear realizations, this forest normalization preserves twisted homology.
The detached root contributes no parameter to the main representation
space; it contributes one independent parallel-section fiber in degree
zero.

## Finite nonabelian census

Exhaustive enumeration gives the following independent check.  “Raw” means
before simultaneous conjugacy.

| coefficient group | commuting pairs | involutions | raw triples | gauge orbits |
|---|---:|---:|---:|---:|
| \(S_2\) | 4 | 2 | 8 | 8 |
| \(S_3\) | 18 | 4 | 72 | 19 |
| \(S_4\) | 120 | 10 | 1200 | 107 |

The orbit-size distributions also partition every raw panel exactly.  This
tests both the relation equations and the simultaneous-conjugacy quotient;
it is not merely a count of abelian characters.

## Coefficient visibility theorem

For an additive abelian coefficient group \(A\), conjugacy is trivial and
the commutator equation is automatic.  Hence

\[
\boxed{\operatorname{Hom}(\pi_1X,A)\cong A^2\times A[2].}
\]

For \(A=\mathbb Z/n\), exhaustive counts for \(2\le n\le6\) are

\[
n^2\gcd(2,n).
\]

Consequently torsion-free additive actions and integer EML deck characters
see only the two free periods.  Modulo an even integer, the `t` class becomes
visible.  For rational units the corresponding normal form is

\[
(\mathbb Q^\times)^2\times\{+1,-1\},
\]

but every prime valuation kills the sign.  The ETP permutation adapter goes
in the opposite direction: its commuting `x,y` and involutive `t` generate
the nonabelian group \(D_8\), because no face requires `t` to commute with
`x` or `y`.

Thus one carrier does not impose one ontology.  It separates three layers:

1. **forest data**, which is gauge-exact under the stated forest and
   face-disjointness hypotheses;
2. **attaching-word data**, which determines the core relation type;
3. **coefficient visibility**, which determines what survives as transport,
   fixed sections, periods, or twisted homology.

This trichotomy explains why the lineages strengthened each other without
collapsing into synonyms.

## Strict nonreflection

Seven explicit collisions prevent a scalar-observer overclaim:

- raw nested transports differ although forest gauge identifies them;
- `[x,y]` is a nonempty attaching word although its ordinary boundary is
  zero;
- the ETP commutator `[t,x]` is nontrivial although all additive characters
  kill it;
- torsion-free actions kill the nontrivial order-two `t` class;
- valuation kills the rational-unit sign;
- symmetric root data kills root order;
- the detached component changes parallel sections but not main holonomy.

The theorem is scoped to this carrier and, for the forest statement, to
face-disjoint unit transports.  It does not assert that arbitrary folds,
nonunit adapters, or missing 3-dimensional coherences enjoy the same normal
form.

~~~text
report  Coh_poly/work497-holonomy-intersection-theorem/v1
digest  cb5c79b373ddada6b0ffde98dbd9fc79257cfc5bb7d80f86795732548b4e3d42
~~~

> **Freeze evidence, not ontology.**
