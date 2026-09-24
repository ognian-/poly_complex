# Theory 256 — finite-free graph towers stop at the derived-limit guard

## Receiver-local question

Batch013-Q-002 juxtaposes [Theory143's finite-free condensed constructor](atlas-deltas/theory143/grammar.jsonl)
`P4671 : (FiniteFreeGraphComplex, CoefficientMap) -> CondensedBaseChange`
with `T179-RESIDUAL-26`, the open request to reconnect a locally finite
unbounded comparison to condensed descent. The latter is a residual, **not**
a grammar input. Theory179's actual `P15433` accepts
`LocallyFiniteUnboundedComplex` and returns `LoopTangentFormalSpan`; it is not
a `CondensedBaseChange` receiver. No record-to-port binding follows from the
two names or from the shared word *finite*.

Here is an exact intermediate boundary in ordinary abelian cochain complexes.
It tests the tower/$\lim^1$ part of the proposed comparison. It does not prove
that inverse limits commute with condensation or completed solid tensoring.

## Finite graph, surjective tower

Let $G$ be a fixed finite graph with $c$ components, $v$ vertices and
$e$ oriented edges, and put $b=e-v+c$. Its cellular cochain complex over
an abelian group $A$ is $A^v\xrightarrow{d}A^e$. A spanning forest exhibits
a unimodular $(v-c)$-minor of the integral incidence matrix; integer row
and column operations yield Smith form with $v-c$ unit entries and the
remaining entries zero. Consequently, after a fixed forest choice and
naturally in coefficient homomorphisms,

\[
H^0(G;A)\cong A^c,\qquad H^1(G;A)\cong A^b.
\tag{256.1}
\]

The displayed coordinates depend on the forest, but the cohomology and
coefficient-change maps do not. For any prime $p$, set

\[
C_n=C^*(G;\mathbb Z/p^n),\qquad C_{n+1}\to C_n
\quad\text{by reduction}.
\]

Every cochain-degree transition is surjective. The corresponding cohomology
towers are also reduction towers of $(\mathbb Z/p^n)^c$ and
$(\mathbb Z/p^n)^b$. Thus they are Mittag--Leffler,
$R^1\!\varprojlim H^i(C_n)=0$, and the termwise limit is
$C^*(G;\mathbb Z_p)$. The same integral Smith form gives

\[
H^i\!\left(\varprojlim C_n\right)
\xrightarrow{\sim}\varprojlim H^i(C_n)
=\begin{cases}
\mathbb Z_p^c&i=0,\\
\mathbb Z_p^b&i=1,\\
0&\text{otherwise.}
\end{cases}
\tag{256.2}
\]

This is a fixed-finite-graph, chosen-prime, ordinary abelian completion
statement. It recovers the coefficient-level part of Theory143's existing
finite-free $p$-adic comparison, now exposed as an explicit tower receiver;
it is **not** a new condensed-perfectoid or unbounded descent theorem.
The finite enumeration in `apoly/theory256_tower.py` independently checks
the predicted $H^0/H^1$ **cardinalities** for three graph shapes and five
moduli. It does not prove Smith form, naturality, transition surjectivity,
or the infinite-limit comparison.

## Finite-free stages do not control arbitrary towers

Take the one-vertex graph and the inverse tower $A_n=\mathbb Z$ with
bonding map multiplication by $p$. Every individual stage is finite free,
but $\varprojlim A_n=0$. The product-shift presentation of derived limit is

\[
R^1\!\varprojlim A_n
=\operatorname{coker}\left(
1-T:\prod_{n\geq0}\mathbb Z\to\prod_{n\geq0}\mathbb Z
\right),\qquad (Ta)_n=p a_{n+1}.
\]

The map $(b_n)\mapsto\sum_{n\geq0}p^n b_n\pmod{\mathbb Z}$
induces an isomorphism

\[
R^1\!\varprojlim(\mathbb Z,\times p)\cong
\mathbb Z_p/\mathbb Z\ne0.
\tag{256.3}
\]

Indeed, a shift coboundary telescopes to the integer $a_0$. Conversely,
if the $p$-adic sum equals $m\in\mathbb Z$, then
$a_n=(m-\sum_{k<n}p^k b_k)/p^n\in\mathbb Z$ solves
$b_n=a_n-pa_{n+1}$. Every $p$-adic integer has digits $b_n$, proving
surjectivity. A digit sequence equal to one at factorial positions and zero
elsewhere has infinitely many zero and nonzero digits, hence is neither an
eventually-zero nonnegative integer nor an eventually-$(p-1)$ negative
integer; it gives an explicit nonzero class.

For the one-term graph complex in degree zero,
$H^1(R\varprojlim C_n)=\mathbb Z_p/\mathbb Z$, whereas
$H^1(\varprojlim C_n)=0$. Therefore *finite-free at every stage* cannot
replace a tower-level ML or derived-completion hypothesis. This is the exact
hostile projection missing from a direct P4671-to-T179 identification.

The general derived-limit product triangle and Milnor short exact sequence
are standard; see [Stacks Project, Section 15.88](https://stacks.math.columbia.edu/tag/07KV)
and its [inverse-system ML criterion](https://stacks.math.columbia.edu/tag/02MY).
The [Stacks discussion of limits of complexes](https://stacks.math.columbia.edu/tag/09B6)
also makes clear why hypotheses on a bounded/perfect complex are not silently
transported to arbitrary unbounded complexes.

## Adjudication and next native input

The B013-Q-002 contact is a **conditional comparison question**, not an
executable path. Equation (256.2) gives a named positive subreceiver for
fixed finite graphs with surjective coefficient towers. Equation (256.3)
proves that the unrestricted finite-stage shortcut fails. To enter
Theory179's open condensed/unbounded task, one still needs an actual functor
from its locally finite unbounded carrier to a specified condensed/solid
receiver, topology and completed-tensor guards, a tower-level ML/derived
limit or uniformity theorem, and any selected untilt/period choices.
The positive and negative cases should both remain searchable.

Authority: elementary proof over abelian groups plus independent finite
enumeration of cardinalities; source-scoped general derived-limit sequence;
no proof in the full condensed or perfectoid category.
`automatic_promotions=0`.
