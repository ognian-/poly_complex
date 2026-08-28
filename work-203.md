# Work 203 — independent review and exact interaction-law promotion

Status: complete.

Date: 2026-08-28.

Eleventh work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 203 independently reconstructs Work 202 and promotes exactly five laws:

1. diagonal restriction of values;
2. diagonal pullback of tangents;
3. the declared-seminorm triangle bound;
4. homology preservation for a chain fold whose kernel comes with an explicit
   integral contraction; and
5. disjoint pointwise lift under finite observation and typed bijective
   reindexing.

Each law has a factor-COPY instance and a safe-real EML instance.  This is a
shared theorem interface, not an assertion that the two carriers are the same
object.

## 2. Clean-room reconstruction

The review first builds its evidence without importing either the Work 202
theorem module or the Work 203 production module.  Only after sealing that
evidence does it compare the public artifacts.

The independent screen performs:

```text
factor values                 125
factor tangents            15,625
factor norm inequalities      125
EML symbolic/norm checks        27
integral contraction identities  6
bounded typed reindex checks   238
failures                        0
```

For the polynomial sector it reconstructs

\[
x_Ly+x_Rz\;\big|_{x_L=x_R=x}=x(y+z)
\]

and the corresponding tangent identity.  For EML it independently derives,
on \(u>0\),

\[
E(u,u)=e^u-\log u,
\qquad
dE\circ d\Delta=(e^u-u^{-1})\,du.
\]

It also checks the factor two-term contraction and the four EML three-term
contraction identities from literal integer matrices.  The lazy test covers
all permutations through size four without introducing cross-index cells;
trillion-sized ambient families are represented only by finite observations.

## 3. What is promoted

The five laws share seven typed hypotheses: a declared domain, a specified
diagonal, shared semantics defined by restriction, tangent data at the same
guarded point, a declared seminorm, an explicitly contracted kernel, and a
finite disjoint observation/reindexing rule.

The shared content can be summarized as

\[
\begin{aligned}
h &= H\circ\Delta,\\
T(h) &= T(H)\circ T(\Delta),\\
\|L+R\| &\leq \|L\|+\|R\|,
\end{aligned}
\]

together with the separate implication

\[
\text{contractible kernel of a surjective chain fold}
\Longrightarrow
\text{acyclic kernel and mapping cone}.
\]

The latter is deliberately not inferred from semantic equality.  The HDAG
counterexample from Work 199 still has cone \(H_1\cong\mathbb Z^{34}\).

## 4. Evidence frozen without freezing ontology

Nine tempting generalizations were rebuilt and rejected independently:

* displayed totalization is not made the ontology of every typed complex;
* local value equality does not erase branch holonomy;
* semantic equality does not manufacture proof cells;
* support/Newton/tropical observables do not determine factors;
* mapping-cone homology is presentation-typed, not a universal history meter;
* neither metric, curvature, nor hardware cost is canonical from semantics;
* lazy `Map_N` does not require ambient enumeration;
* six carrier sectors are not forced into one object; and
* a hardware-dependent EML winner is not lifted as a mathematical law.

Every boundary retains a concrete reopening datum.  A future theorem may cross
one of them by supplying that datum; Work 203 does not declare the lane dead.

## 5. Adversarial comparison

After clean reconstruction, twelve public-comparison rows match the production
artifact.  All fourteen production mutations and eight review mutations are
rejected.  The reviewer therefore recommends release of the five-law package.

The unchanged Lean source is compiled again with warnings as errors.  It has
eleven distinct anchors used by the promoted package and contains no proof
escape.

## 6. Frozen identifiers

Production report:

```text
Coh_poly/work203-interaction-exact-promotion/v1
1052bd3594dd88f40c4b79a1d26779c16043f79aa9dbef42bc8d881342efbdef
```

Independent review:

```text
Coh_poly/work203-interaction-independent-review/v1
clean   248e926b159a8c3206cccc2cb858a5e218219e33376c471c61efc52c9b7d33be
public  9803d0c04ae2121967a9c986a5e8c05edadc66a326ae2165f43c9449a9090586
combined 8127986c5c20179e81318a602fbe96638139391d8968d1b29a118bb51c7d25cd
```

Work 204 can now synthesize the evidence atlas and publish Theory 11 without
silently converting retained boundaries into negative dogma.
