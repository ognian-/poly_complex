# Iter_D evaluator

Claim 146.92. A first native Iter_D evaluator handles affine recurrence x -> 2x+1 over an
indexed interval.  Structural induction gives Iter(n,x)=2^n x+(2^n-1), and
exact checks through n=20 agree with materialization.  This is a small total
fragment, not a general recursion engine.

> **Freeze evidence, not ontology.**
