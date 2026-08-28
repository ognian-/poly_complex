# Work 212 — target-specific extraction from one exact certificate

Status: complete.

Date: 2026-08-28.

Eighth work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 212 keeps one guarded EML semantic certificate fixed and varies only the
observer.  The displayed and shared realizations compute the same value and
first derivative, but their resource vectors are Pareto-incomparable:

\[
\begin{array}{c|cc}
&\text{primitive cells}&\text{fanout materializations}\\\hline
\text{displayed}&3&0\\
\text{shared}&2&1.
\end{array}
\tag{212.1}
\]

A compute-dominant algebra selects the shared realization; a fanout-dominant
algebra selects the displayed one.  For an occurrence-audit query, the shared
candidate is not merely expensive but ill-typed because its fold has erased
the occurrence difference and diamond.

A bounded guarded e-graph baseline reaches the same scalar normal form.  It
does not retain the cellular kernel in this encoding, while the cellular
model does not replace term-congruence saturation.  The comparison therefore
locates complementary strengths rather than declaring a winner.

## 2. The fixed semantic certificate

For real (x), put (u=e^x>0).  The displayed and shared computations are

\[
E(e^x,e^x),
\qquad
E(u,u),quad u=e^x,
\tag{212.2}
\]

with (E(a,b)=e^a-\log b).  Both normalize to

\[
f(x)=e^{e^x}-x,
\qquad
f'(x)=e^{e^x}e^x-1.
\tag{212.3}
\]

Four symbolic identities and 25 value plus 25 derivative samples pass.  The
certificate is anchored to Work 207's exact fold square between ranks

\[
(5,5,1)\longrightarrow(3,2,0),
\tag{212.4}
\]

and its split resolution.  It certifies output and tangent agreement, not an
isomorphism of occurrence-state sets.

## 3. Two declared cost algebras

Both costs use tropical-style alternative selection by `min` and composition
by addition.  Their weights are deliberately target-specific.

The compute-dominant algebra assigns weights (10) to a primitive and (1)
to a fanout:

\[
C_c(\text{displayed})=30,
\qquad
C_c(\text{shared})=21.
\tag{212.5}
\]

The fanout-dominant algebra assigns weights (1) and (4):

\[
C_f(\text{displayed})=3,
\qquad
C_f(\text{shared})=6.
\tag{212.6}
\]

Thus opposite exact representatives are extracted from the same semantic
class.  Neither cost follows intrinsically from that class, and neither
candidate dominates the other in (212.1).

## 4. Typing precedes scalar optimization

An output-and-first-tangent query admits both candidates.  An occurrence
audit additionally asks for `uL-uR` and `diamond`.  Only the displayed
resolution exposes those fields, so the shared target is rejected before a
cost is evaluated.

This gives a useful compiler discipline:

\[
\boxed{
\text{filter by required semantic interface, then minimize declared cost}.}
\tag{212.7}
\]

Replacing a missing observation with a large penalty would incorrectly
pretend that the datum could be recovered at some price.

## 5. A bounded e-graph-style baseline

The baseline contains seven term nodes and two rules:

\[
E(a,b)\to e^a-\log b,
\qquad
\log(e^x)\to x\quad[x\in\mathbb R].
\tag{212.8}
\]

Two explicit unions and one congruence merge leave four e-classes and place
the EML macro in the same class as

\[
e^{e^x}-x.
\tag{212.9}
\]

The identical `exp(x)` subterm is naturally shared.  The bounded term
encoding, however, carries no `uL-uR`, diamond, chain boundary, or contraction
record.  These could be added as types or analyses; their current absence is
a scoped comparison, not an impossibility claim.

The guard in (212.8) is load-bearing.  For complex (x=2\pi i), principal
\(\log(e^x)=\log(1)=0\ne x\).

## 6. Consequence

The evidence suggests a multilevel optimizer rather than one universal IR:

```text
typed cellular certificate -> admissible interfaces and resolution data
term congruence             -> scalar algebraic alternatives
declared cost algebra       -> target-specific representative.
```

Work 212 claims no performance result, canonical hardware cost, global EML
winner, or superiority over e-graphs.

The report identifier is

```text
Coh_poly/work212-target-specific-extraction/v1
```

with digest

```text
ca08d90682198aae14aaed0cb1590e1888b948d83b0db3bf9a7f91e3f34a1868
```

Work 213 will now score the six completed lanes against the frozen tournament
rubric before any generic theorem is chosen.
