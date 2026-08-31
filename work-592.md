# Work 592 — Reflective r4 and proof-carrying realization

Status: complete. Date: 2026-08-31.

Reflective format r4 is additive: r1, r2, and r3 remain unchanged.  R3 made
positive observer reflection and constructor stability proof-carrying.  R4
does the corresponding job for constructors and promotions.

Every constructor now declares:

- source, target, kind, and mathematical scope;
- nonempty preconditions and postconditions;
- what it preserves and what it forgets;
- whether it is algebraic, cellular, or homotopical;
- one externally discharged obligation and authenticated evidence root.

A promoted composite must additionally be a composable path with its own
external obligation.  The first positive control is the exact-quadratic
realization square:

\[
\begin{array}{ccccc}
A&\longrightarrow&(P_A,S_A)&\longrightarrow&M_A
\longrightarrow\Gamma(M_A)\\
&&\downarrow&&\uparrow\\
&&X_A&\longrightarrow&\pi_3(X_A).
\end{array}
\]

The upper route is algebraic.  The lower route constructs a finite CW
complex and then uses the integral-cover Whitehead theorem.  The comparison
cell is discharged only because \(H_4=H_3=0\) and
\(\pi_2(X_A)=M_A\) were separately proved.

Five constructors—three algebraic, one cellular, and one homotopical—and two
complete promotion paths are recorded.  Fifteen mutations of scope,
conditions, loss declarations, levels, composability, obligations, trust,
and self-certification are rejected.

The checker contract is intentionally asymmetric:

~~~text
search output          candidate or counterexample, never theorem
reflective structure   proof-carrying visibility and composition
promotion authority    external obligation plus mathematical review
self-certification     forbidden
~~~

Thus the framework can express a theorem about its own constructor tower
without becoming the authority that proves the theorem.

> **Freeze evidence, not ontology.**
