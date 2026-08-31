# Work 493 — nested forest–holonomy separation

Status: complete. Date: 2026-08-31.

## The theorem

Let a finite typed 2-complex consist of a retained core together with rooted
forest whiskers, and suppose no 2-cell attaching word traverses a whisker.
Give every oriented edge invertible transport in a fixed fiber category.
Then:

1. tree transport gives an explicit twisted special contraction from the
   full complex to the rooted core;
2. a nested sequence of forest contractions composes exactly, with

   \[
   p=p_1p_0,\qquad i=i_0i_1,
   \qquad h=h_0+i_{0,1}h_1p_0;
   \]

3. transport along a nested path factors in path order;
4. the corresponding root frame factors in reverse inverse order;
5. every whisker transport gauges to identity;
6. core cycle holonomy, attaching words, and twisted homology are unchanged.

Thus fold redundancy and higher holonomy occupy complementary summands:

\[
\boxed{
\text{nested forest fold removes acyclic transport pairs;
holonomy remains on the higher core}.}
\]

The hypothesis that faces avoid fold edges is sufficient and deliberately
scoped.  A later transported-Tietze theorem could weaken it, but is not
needed here.

## Exact shared-carrier realization

A rank-two local system was chosen with noncommuting matrices on the two
successive path stages.  All choice, history, and direct contraction
identities hold on both `C0` and `C1`, and all projection/inclusion chain
maps commute with `d1` and `d2`.

The nested path from `choice-a` is

\[
P_a=G_{\mathrm{history}}G_{\mathrm{choice}},
\]

and the reversed product is different.  Its root frame is

\[
B_a=P_a^{-1}
=G_{\mathrm{choice}}^{-1}G_{\mathrm{history}}^{-1}.
\]

This makes noncommutative ordering load-bearing rather than editorial.

After gauge, all five fold-edge transports are identity.  The four core loop
matrices and all three attaching words remain literally unchanged.  The
full and reduced twisted homology profiles agree:

\[
(H_2,H_1,H_0)=(2,2,2).
\]

The final `H0=2` retains the main and detached release roots.  No graph cycle
or face is collapsed.

## Consequence for the unified framework

This is stronger than saying that a tree is contractible.  It proves that
the fold is compatible with nontrivial, noncommuting coefficient transport
and with a genuine 2-dimensional Fox boundary.  It supplies a precise
adapter between the HDAG fold line and the higher poly/ETP/EML/factorization
line:

~~~text
presentation whiskers  -> explicit nested contraction;
core loops             -> holonomy generators;
core faces             -> admissible holonomy relations;
coefficient adapter    -> which representations and sections are visible.
~~~

~~~text
report  Coh_poly/work493-nested-forest-holonomy/v1
digest  5202c406da0b74fe7f2c1f9b9e3ce98a0829e0bcb56001f3f554f944649bcaa6
~~~

> **Freeze evidence, not ontology.**
