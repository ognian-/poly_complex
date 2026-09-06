# Arithmetic presentation-curvature theorem

Status: proved for free-group abelianization and the twenty frozen
presentation-constructor pairs. Date: 2026-09-06.

## Ordered normal-form section

Let \(F_r=\langle x_1,\ldots,x_r\rangle\) and let

\[
 \operatorname{ab}:F_r\longrightarrow\mathbb Z^r
\]

be abelianization.  Choose the ordered-word section

\[
 s(a_1,\ldots,a_r)=x_1^{a_1}\cdots x_r^{a_r}.
\tag{PC.1}
\]

Its nonabelian factor set is

\[
 \alpha(u,v)=s(u)s(v)s(u+v)^{-1}\in[F_r,F_r].
\tag{PC.2}
\]

Already in \(F_2\),

\[
 \alpha(e_2,e_1)=yxy^{-1}x^{-1}\ne1,
 \qquad \alpha(e_1,e_2)=1.
\tag{PC.3}
\]

For a word \(w\), retain its vertical remainder

\[
 n(w)=w,s(\operatorname{ab}w)^{-1}.
\tag{PC.4}
\]

Writing \({}^u k=s(u)ks(u)^{-1}\), exact free reduction gives

\[
 \boxed{n(pq)=n(p)\,{}^{\operatorname{ab}p}n(q)\,
 \alpha(\operatorname{ab}p,\operatorname{ab}q).}
\tag{PC.5}
\]

Equation (PC.5) is a presentation-fold reconstruction law: abelianization is
the fold, \(n\) is its retained fibre, and \(\alpha\) corrects the failure of
the ordered section to multiply.

## Frozen constructor family

Every one of Work 1285's twenty pairs has the same exponent data on its two
sides.  For such a pair, the relative vertical word is

\[
 n(w_L)n(w_R)^{-1}=w_Lw_R^{-1}.
\tag{PC.6}
\]

All eight free-pair controls reduce to the identity.  All twelve swap,
conjugation, commutator-orientation, and block-swap candidates have a
nonidentity relative vertical word.  This closes the previously requested
native presentation-curvature interpretation.

Fox columns remain observers of these vertical words.  They are not the
factor set itself, and unequal words or Fox columns do not prove that the
resulting presentations define inequivalent groups under arbitrary Tietze
moves.

## Central carry control

For

\[
 0\to m\mathbb Z\to\mathbb Z\to\mathbb Z/m\to0
\]

with least-residue section, the additive factor set is

\[
 \kappa(a,b)=s(a)+s(b)-s(a+b)=
 m\left\lfloor\frac{a+b}{m}\right\rfloor.
\tag{PC.7}
\]

It obeys the ordinary two-cocycle identity.  This is the central,
square-zero-style shadow of (PC.2), while free-group conjugation records the
nonabelian coefficient transport lost by abelianization.

The executable artifact verifies (PC.2)--(PC.7) by exact free reduction,
including 729 nonabelian factor panels, 1,600 word-pair reconstruction
panels, all twenty frozen pairs, and every carry triple for moduli two
through nine.

> **Freeze evidence, not ontology.**
