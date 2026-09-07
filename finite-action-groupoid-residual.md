# Quotient witnesses upgrade from sets to action groupoids

Status: exact finite groupoid theorem. Date: 2026-09-07.

Let `B=F_5[t]/(t^2-2)` and let `C_2` act by scalar sign:
`x -> -x`.  The quotient set has thirteen elements, but the action groupoid

\[
 [B/C_2]                                                   \tag{1839.1}
\]

has fifty arrows.  The zero object has isotropy `C_2`; every nonzero object
has trivial isotropy.  Passing only to orbit labels forgets this automorphism
loop.

Trace is equivariant for the sign action on the base:

\[
 \operatorname{Tr}(-x)=-\operatorname{Tr}(x),             \tag{1839.2}
\]

so it induces a functor of action groupoids

\[
 [B/C_2]\longrightarrow[A/C_2].                           \tag{1839.3}
\]

Norm is invariant,

\[
 N(-x)=N(x),                                               \tag{1839.4}
\]

and therefore lands in the discrete quotient observer.  These are different
variance patterns over the same groupoid.

The residual coefficient fibration over an orbit retains:

\[
 (\text{representatives},\text{action arrows},
   \text{isotropy},\text{trace transport},\text{norm value}). \tag{1839.5}
\]

This is the first actual stacky upgrade of Theory 91's witness fibre.  It is
a finite action groupoid, not an algebraic stack or an infinity-category.

