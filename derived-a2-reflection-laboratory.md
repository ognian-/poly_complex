# Isolated `A2` reveals a central shift behind the BGP shadow braid

Status: exact cone/fibre laboratory established at Work 2104.

Take the quiver `1 -> 2`.  Unlike an adjacent edge inside a larger
orientation, both paths are admissible on the isolated edge:

\[
 121\quad\text{by successive source reflections},
 \qquad
 212\quad\text{by successive sink reflections}.          \tag{A2.1}
\]

Ordinary reflection kills the simple at the reflected source or sink.  Its
derived replacement does not.  For an arrow of complexes `f:A->B`, source
reflection uses `Cone(f)` and sink reflection uses the fibre
`Cone(f)[-1]`.  These give explicit complexes in every intermediate heart.

The calculation on the three indecomposable heart objects

\[
 S_1=(k\to0),\qquad S_2=(0\to k),\qquad
 P_1=(k\xrightarrow{1}k)                                 \tag{A2.2}
\]

finds

\[
 \begin{array}{c|c|c}
 X&\mathbb L_{121}(X)&\mathbb R_{212}(X)\\ \hline
 S_1&S'_2[1]&S'_2[-1]\\
 S_2&S'_1[1]&S'_1[-1]\\
 P_1&(k\xleftarrow{1}k)[1]&(k\xleftarrow{1}k)[-1]
 \end{array}                                             \tag{A2.3}
\]

in the convention `C[m]^n=C^{n+m}`.  Equivalently, every observed generator
satisfies

\[
 \boxed{\mathbb L_{121}(X)\simeq\mathbb R_{212}(X)[2].}  \tag{A2.4}
\]

The unshifted derived profiles differ, while their Euler vectors agree.  An
even shift is invisible on `K0`; this is exactly why Work 2084 could see a
Weyl braid without seeing its derived lift.

This is not yet a natural-isomorphism theorem.  It identifies the first
missing datum: source and sink lifts are opposite braid lifts, and their
comparison has a central cohomological residual.  Work 2105 constructs the
chain comparison; Work 2106 tests morphism naturality.

The use of cone/fibre derived BGP equivalences is consistent with the
standard derived-reflection construction for hereditary quivers; see
[Zhu, Lemma 2.1](https://arxiv.org/html/math/0511380#S2).

Evidence: [derived laboratory](evidence/Derived-A2-reflection-laboratory-v1.json).

