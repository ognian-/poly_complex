# Hyperroots do not select source roots

Let `q : F_7 -> F_7/{+/-1}` and fix the polynomial

\[
 f(T)=1+T^2.
\]

The element `-1=6` is not a square in `F_7`, so `f` has no source root.  In
the quotient hyperfield, however, the class `[1]` is a root of `q_*f`:

\[
 0\in [1]\boxplus[1]=\{[0],[2]\}.
\]

The zero witness chooses opposite representatives `1+6=0`.  This is legal
for quotient hyperaddition, but the second representative is not the fixed
constant coefficient `1`.  Thus a hyperroot certifies compatible local
representatives, not a root of the fixed source polynomial.

The forward statement remains sound: every actual source root maps to a
hyperroot.  The converse needs a simultaneous-lift condition, precisely the
kind of witness compatibility retained by the typed residual fibration.

This separates three notions that factorization must not collapse:

1. zero membership in a hyperfield evaluation;
2. a simultaneous representative lift;
3. a factorization in an associative coefficient envelope.

The exhaustive finite certificate is
[here](evidence/hyperroot-lift-obstruction-v1.json).

> **Freeze evidence, not ontology.**
