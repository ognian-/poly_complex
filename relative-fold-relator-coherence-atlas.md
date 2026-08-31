# Relative Fold–Relator Coherence Atlas

Status: Work 512 publication companion. Date: 2026-08-31.

## Frozen evidence

| datum | exact value |
|---|---|
| format | `Coh_poly/typed-three-complex/v1` |
| source carrier | `Coh_poly/relative-fold-relator-carrier/v1` |
| source SHA-256 | `fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d` |
| source semantic digest | `3fda5509c4af8e0a7eeec99c43b3ab6c6817aa42b2f509ccdc7189ad842fb5dd` |
| quotient carrier | `Coh_poly/relative-fold-relator-quotient/v1` |
| quotient SHA-256 | `07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb` |
| quotient semantic digest | `b788d88d59b45ca99db35d5c7a98405546494785a7b21a4082252be36ab01fe3` |
| Work2 cells retrofitted | `0` |

## Carrier registry

~~~text
leaf u                               root r
  (a loop)                            (t,x,z loops)
     \                                  /
      +------------- f --------------->+

faces:
  A = a                  based at leaf
  X = x                  based at root
  R = f x f^-1 a^-1     based at leaf
  T = t^2                based at root

3-shell based at leaf:
  C = R A (f X f^-1)^-1
~~~

| stratum | count | role |
|---|---:|---|
| vertices | 2 | leaf/root frames and semantic fibers |
| edges | 5 | one fold plus four retained loops |
| faces | 4 | two kills, one transported relation, one torsion relation |
| 3-cells | 1 | literal relation among `R,A,X` |
| fold stages | 1 | relative-transport forest policy |
| adapter slots | 7 | separate coefficient/semantic lanes |

Literal shell expansion:

~~~text
f x f^-1 a^-1 a f x^-1 f^-1  ->  empty
~~~

## Quotient registry

| source datum | quotient datum | section/root lift |
|---|---|---|
| `leaf,root` | `root` | chosen tree path |
| `f` | empty path | presentation gauge |
| `a` | `a` | `f^-1 a f` |
| `t` | `t` | `t` |
| `x` | `x` | `x` |
| `z` | `z` | `z` |
| `A=a` | `a` | tree conjugate of `A` |
| `X=x` | `x` | `X` |
| `R=f x f^-1 a^-1` | `x a^-1` | tree conjugate of `R` |
| `T=t^2` | `t^2` | `T` |
| `R A (f X f^-1)^-1` | `R A X^-1` | transported shell |

Expanded shell pushforward is exact before reduction:

~~~text
f x f^-1 a^-1 a f x^-1 f^-1
             | q
             v
x a^-1 a x^-1
~~~

## Ordinary topology registry

| invariant | source | quotient |
|---|---:|---:|
| `(C0,C1,C2,C3)` | `(2,5,4,1)` | `(1,4,4,1)` |
| `(rank d1,rank d2,rank d3)` | `(1,3,1)` | `(0,3,1)` |
| `d1*d2` | zero | zero |
| `d2*d3` | zero | zero |
| rational `(H3,H2,H1,H0)` | `(0,0,1,1)` | `(0,0,1,1)` |
| integral `H1` | `Z + Z/2` | `Z + Z/2` |
| integral `H2,H3` | `0,0` | `0,0` |
| `pi1` | `Z/2 * Z` | `Z/2 * Z` |

Source face order `A,X,R,T` gives

\[
d_3=(1,-1,1,0)^{\mathsf T}.
\]

The quotient maps satisfy all chain equations through `d3`, retract in every
degree, and have a special tree contraction in degrees zero and one.

## Twisted Fox registry

~~~text
fibers       columns
edge action  left transport
derivative   right suffix Fox
identity     r-I = sum_g (g-I) D_g^R(r)
construction normalize f -> build quotient -> pull back frames
~~~

For fold transport `F`,

\[
d_3=(I,-F,I,0)^{\mathsf T}.
\]

| coefficient system | flat | source = quotient `(H3,H2,H1,H0)` |
|---|---:|---:|
| trivial scalar | yes | `(0,0,1,1)` |
| free `z=2` | yes | `(0,0,0,0)` |
| sign `t=-1` | yes | `(0,1,1,0)` |
| mixed `z=2,t=-1` | yes | `(0,1,1,0)` |
| rank-two `z=diag(2,1),t=swap` | yes | `(0,1,1,0)` |
| ETP/root permutation module `S3` | yes | `(0,1,2,1)` |
| nonflat `x` | no | not assigned |

Sentinels:

| wrong choice | exact failure |
|---|---|
| `X` block `-I` | `d2*d3 != 0` |
| `X` block `-F^-1` | `d2*d3 != 0` |
| nonflat face | `d1*d2 != 0` |
| remove 3-cell | face flatness remains, relation `H2` returns |

## Flat-moduli registry

\[
\operatorname{Flat}_{\Gamma}(K)/\operatorname{Gauge}
=
\{(Z,S):S^2=1\}/\text{simultaneous conjugacy}
=
\operatorname{Hom}(\mathbb Z/2*\mathbb Z,\Gamma)/\Gamma.
\]

| group | order | involutions | raw quotient pairs | raw source assignments | gauge classes |
|---|---:|---:|---:|---:|---:|
| `S2` | 2 | 2 | 4 | 8 | 4 |
| `S3` | 6 | 4 | 24 | 144 | 7 |
| `S4` | 24 | 10 | 240 | 5760 | 23 |

Orbit-size profiles:

~~~text
S2  1:4
S3  1:1, 2:1, 3:3, 6:2
S4  1:1, 3:3, 6:9, 8:1, 12:4, 24:5
~~~

For abelian `A`:

\[
\operatorname{Hom}(\pi_1,A)=A\times A[2].
\]

| coefficient | number of characters | nonzero `t` visible |
|---|---:|---:|
| `Z/2` | 4 | yes |
| `Z/3` | 3 | no |
| `Z/4` | 8 | yes |
| `Z/5` | 5 | no |
| `Z/6` | 12 | yes |
| `Z` | free `Z<z>` | no |
| `Q^x` | `Q^x x {+1,-1}` | sign |

## Adapter registry

| lineage | realization on the carrier | proved gain | nonreflection boundary |
|---|---|---|---|
| poly complex | complete typed paths, faces, shell and adapter placement | high-information common carrier | scalar face sum does not reconstruct words/shells |
| fold / HDAG | `f` as relative forest presentation edge | may cross faces and shells when transported | cycles retain residual holonomy; nonunits are not gauge |
| object per dimension | path / relation / syzygy degree | literal 3-dimensional coherence now supplied | homology does not manufacture cells |
| ETP | invertible proof comparisons, face proofs, supplied 3-proof relation | transitive nonabelian `S3`; shell removes three `H2` directions | directed repair and residual `H2` are different data |
| EML | integer logarithm deck on `z` | branch transport survives fold gauge | exponentiation forgets deck; no global log inferred |
| formal action | additive character and Laurent `q^z` | exact fold potential separated from loop period | specialization may forget formal exponent |
| factor units | rational-unit local system | exact fold unit and surviving free/sign holonomy separated | product forgets factor slots |
| valuations | additive unit observer | `v2(z)=1`, `v5(f)` recognized as exact | every prime valuation kills sign |
| roots | ordered-root permutation local system | nonabelian `S3` monodromy | symmetric polynomial forgets root order |

## Coherence registry

| question | exact answer |
|---|---|
| are all ETP face actions flat? | yes |
| does flatness infer the 3-cell? | no |
| ETP `H2` without 3-cell | dimension 4 |
| rank of supplied 3-boundary | 3 |
| ETP `H2` with 3-cell | dimension 1 |
| is residual `H2` a proof-cell count? | no |
| does 3-cell change additive `H1`? | no |
| does 3-cell change ordinary relation `H2`? | yes, `1 -> 0` |

## Visibility-poset registry

~~~text
typed based words and ordered shells
       |                         |
       v                         v
ordinary incidence          twisted transport
                                  /       \
                                 v         v
                         factor units   root permutations
                            |                |
                            v                v
                        valuations      symmetric data
                            |
                            v
                         products
~~~

| collision | structure forgotten |
|---|---|
| literal shell versus reordered shell under ordinary `d3` | order and free cancellation |
| `F=5` versus `F=7` under ordinary `d3` | twisted whisker coefficient |
| `-1` versus `+1` under valuations | torsion sign |
| `(6,35)` versus `(30,7)` under product | factor slots and individual valuations |
| root swap versus identity under symmetric polynomial | ordered monodromy |
| trivial versus factor coefficients under ordinary `H2` | coefficient-sensitive relation class |
| logarithm decks under exponentiation | winding/deck number |
| conjugate `S3` pairs as raw matrices | gauge class |

## Attack registry

| disposition | count |
|---|---:|
| typed/mathematical rejection | 21 |
| explicit overclaim counterexample | 12 |
| semantic separation | 6 |
| total | 39 |

Coverage includes typed paths, topology, coherence, coefficients, torsion,
ETP, EML, action, factorization, gauge, geometry, orientation, and
serialization.  No frozen-carrier bug was found.

## Reopening registry

| priority | lane | entry probe |
|---|---|---|
| immediate | nested/multiple forest edges | second crossing fold and interacting shell |
| immediate | multiple literal syzygies | second independent 3-cell |
| immediate | disconnected groupoids | componentwise root/gauge theorem |
| high | nonliteral relation identities | crossed-module/Peiffer witness |
| high | fold cycles | maximal forest plus residual holonomy |
| high | nonunit transport | one span- or relation-valued fold |
| medium | metric/action coupling | metric energy with separate transport field |
| medium | coefficient base change | Bockstein for the `t` class |
| deferred | convention-neutral Fox theory | left/right bimodule comparison |

Permanently closed lanes: `0`.

## Clean-room registry

| check | result |
|---|---|
| runtime inputs | two sealed JSON archives |
| campaign modules imported | 0 |
| decisive reconstruction clauses | 27 |
| mismatches | 0 |
| ordinary topology and Smith invariants | recovered |
| path/face/shell quotient | recovered |
| special contraction through `d3` | recovered |
| six twisted panels | recovered |
| ETP `S3` and `H2` drop | recovered |
| modular and finite moduli counts | recovered |
| factor/root/poly collisions | recovered |

## Promotion boundary

Promoted:

- finite typed 3-complex format with relative face-crossing folds;
- path, relator, and literal-syzygy transport under forest collapse;
- ordinary and right-Fox twisted covariance through `d3`;
- the flat-moduli normal form and coefficient consequences;
- conditional ETP, EML/action, factor, valuation, root, and poly adapters;
- a five-layer unification with nonreflecting observers.

Not promoted:

- arbitrary fold cycles;
- nonunit local-system gauge;
- arbitrary nonliteral 3-cell attachments;
- a global analytic logarithm or continuum action;
- metric measure as coefficient transport;
- one common adapter ontology;
- observer faithfulness.

## Preferred successor

~~~text
nested relative coherence:
  second acyclic crossing fold
  + second independent 3-cell
  + shell interchange

nonliteral coherence:
  one crossed-module / Peiffer identity
  + relative transport
  + Fox and ETP comparison
~~~

The first probes composition of the present theorem.  The second probes
whether its literal syzygy layer extends to a genuine algebraic 2-type.

> **Freeze evidence, not ontology.**
