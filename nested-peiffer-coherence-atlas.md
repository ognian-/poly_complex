# Nested Relative and Peiffer Coherence Atlas

Status: Work 524 publication companion. Date: 2026-08-31.

## Frozen evidence

| datum | exact value |
|---|---|
| format | `Coh_poly/typed-coherence-complex/v2` |
| carrier | `evidence/nested-peiffer-carrier-v2.json` |
| carrier SHA-256 | `cb3ff2161772163409a33fe17464d098e17ce3dfef9e04098540b727f1f310fa` |
| quotient | `evidence/nested-relative-quotient-v1.json` |
| quotient SHA-256 | `7cd638087208010371ee2395a1fb4cad1011237116510157f2de370fe4f9ed04` |
| Peiffer certificate | `evidence/peiffer-crossed-module-certificate-v1.json` |
| integral chains | `evidence/nested-integral-chains-v1.json` |
| twisted chains | `evidence/nested-twisted-three-chain-v1.json` |
| adapter intersection | `evidence/nested-adapter-intersection-v1.json` |
| theorem archive | `evidence/nested-peiffer-coherence-theorem-v1.json` |
| attacks | `evidence/nested-peiffer-boundary-attacks-v1.json` |
| clean room | `evidence/nested-peiffer-cleanroom-v1.json` |
| predecessor files mutated | `0` |
| Work2 cells retrofitted | `0` |

## Carrier registry

~~~text
u --f--> m --g--> r
|         |         |
a         b         x,t,z     loops

A=a       B=b       X=x       T=t^2
R=f b f^-1 a^-1
S=g x g^-1 b^-1
D=f g x g^-1 f^-1 a^-1
~~~

| stratum | count | role |
|---|---:|---|
| objects | 3 | leaf, middle, root frames |
| arrows | 7 | two fold edges, three relation loops, torsion/free loops |
| faces | 7 | kills, adjacent/direct transport, torsion |
| 3-cells | 4 | three literal shells, one Peiffer certificate |
| fold stages | 2 | ordered acyclic root changes |
| adapter slots | 6 | action/EML, crossed module, ETP, factor/root, fold, poly |

Literal cells:

~~~text
C_ab         R A (f B f^-1)^-1
C_bx         S B (g X g^-1)^-1
C_composite  D R^-1 (f S f^-1)^-1
~~~

Peiffer cell:

~~~text
P = R
Q = f S f^-1
<P,Q> = P Q P^-1 (^{boundary(P)} Q)^-1
~~~

## Coherence-kind registry

| property | literal shell | Peiffer certificate |
|---|---:|---:|
| stored inputs | ordered signed face occurrences | two positive based face occurrences |
| whiskers retained | yes | yes, including acted whisker |
| face-token normal form required nonempty | no | yes |
| expanded edge boundary empty | yes | yes |
| ordinary face linearization | generally nonzero | zero |
| semantic justification | fixture word cancellation | quotient by Peiffer elements |
| inferred from `d3` | never | never |

The valid Peiffer word has four irreducible face tokens.  Its naïve
commutator and inverse-action variants have the same zero face vector but
nonempty edge boundary.

## Nested quotient registry

| stage | objects | fold edges left | `R` | `S` | `D` |
|---|---:|---|---|---|---|
| source | 3 | `f,g` | `f b f^-1 a^-1` | `g x g^-1 b^-1` | `f g x g^-1 f^-1 a^-1` |
| after `f` | 2 | `g` | `b a^-1` | `g x g^-1 b^-1` | `g x g^-1 a^-1` |
| root | 1 | none | `b a^-1` | `x b^-1` | `x a^-1` |

Exact checks:

| comparison | checks | failures |
|---|---:|---:|
| path composition | 11 | 0 |
| face sections/tree conjugacy | 7 | 0 |
| literal shell transport | 9 | 0 |
| Peiffer token transport | 3 | 0 |
| relation composition | 3 | 0 |

The staged and direct root cores are identical.  At every stage, `D` is the
reduced product of the properly whiskered `S` followed by `R`.

## Ordinary chain registry

Face order: `A,B,D,R,S,T,X`.

3-cell order: `C_ab,C_bx,C_composite,P_RS`.

| invariant | value |
|---|---:|
| `(rank d1,rank d2,rank d3)` | `(2,4,3)` |
| `d1*d2` | zero |
| `d2*d3` | zero |
| rational `(H3,H2,H1,H0)` | `(1,0,1,1)` |
| Smith invariants | `(1,1,1,2)` |
| integral `H1` | `Z + Z/2` |
| integral `H2` | `0` |
| integral `H3` | `Z` |
| `pi1` | `Z/2 * Z` |

Columns:

~~~text
C_ab         A - B + R
C_bx         B + S - X
C_composite  D - R - S
P_RS         0
~~~

Derived direct column:

~~~text
C_ab + C_bx + C_composite = A + D - X
~~~

| variant | rational `(H3,H2,H1,H0)` |
|---|---:|
| all four cells | `(1,0,1,1)` |
| without Peiffer | `(0,0,1,1)` |
| without composite shell | `(1,1,1,1)` |
| mod 2, all cells | `(1,1,2,1)` |

## Contraction registry

Convention: `1-iq=dh+hd`.

~~~text
h_f(u)   = -f
h_g(m)   = -g
h_fg(u)  = -f-g
h_fg(m)  = -g
~~~

Composition:

\[
h_{fg}=h_f+i_fh_gq_f.
\]

| check family | count | failures |
|---|---:|---:|
| chain squares | 9 | 0 |
| retractions | 12 | 0 |
| homotopy identities | 12 | 0 |
| quotient composition by degree | 4 | 0 |
| section composition by degree | 4 | 0 |

## Twisted right-Fox registry

~~~text
fibers       columns
path action  left
derivative   right suffix Fox
inner fold   F
outer fold   G
path fg      G F
~~~

Source shell blocks:

| cell | nonzero blocks |
|---|---|
| `C_ab` | `A:I, B:-F, R:I` |
| `C_bx` | `B:I, S:I, X:-G` |
| `C_composite` | `D:I, R:-I, S:-F` |
| `P_RS` | zero under flat face holonomy |

Nested formula:

\[
C_{direct}=C_{ab}+C_{bx}\circ F+C_{composite}
=(A:I,D:I,X:-GF).
\]

For the noncommuting rank-two panel:

| invariant | value |
|---|---:|
| source ranks | `(6,7,6)` |
| twisted `(H3,H2,H1,H0)` | `(2,1,1,0)` |
| source/middle/root boundary squares | all zero |
| `q_f,q_g,q_fg` chain squares | all zero |
| `q_g*q_f=q_fg` | all four degrees |

Sentinels:

| mutation | result |
|---|---|
| `-GF -> -FG` | `d2*d3 != 0` |
| Peiffer acted `F -> F^-1` | `d2*d3 != 0` |
| omit middle input `F` | remains a cycle, but is not the direct typed map |
| commute `F,G` | order sentinel becomes blind |
| nonflat `X` | `d1*d2 != 0`; no local-system homology |
| singular fold | frame inverse absent |

Covariance under fold frames, face bases and orientations is exact.

## Crossed-module registry

| stage | face-token normal length | edge-boundary normal length | Peiffer-quotient normal length |
|---|---:|---:|---:|
| source | 4 | 0 | 0 |
| middle | 4 | 0 | 0 |
| root | 4 | 0 | 0 |

Naturality checks:

~~~text
q(boundary P) = boundary(qP)
q(^{boundary P} Q) = ^{boundary(qP)} qQ
q(<P,Q>) = <qP,qQ>
~~~

All nine stage/direct naturality checks pass.  Base-group equivariance passes.

## Flat-moduli registry

\[
\operatorname{Flat}_{\Gamma}(K)/\operatorname{Gauge}
=\{(Z,T):T^2=1\}/\Gamma.
\]

| group | order | involutions | root pairs | source raw assignments | gauge orbits |
|---|---:|---:|---:|---:|---:|
| `S2` | 2 | 2 | 4 | 16 | 4 |
| `S3` | 6 | 4 | 24 | 864 | 7 |
| `S4` | 24 | 10 | 240 | 138240 | 23 |

For `Z/n`:

| `n` | normalized characters | raw source cocycles |
|---:|---:|---:|
| 2 | 4 | 16 |
| 3 | 3 | 27 |
| 4 | 8 | 128 |
| 5 | 5 | 125 |
| 6 | 12 | 432 |

## Adapter registry

| lineage | exact realization | strengthened capability | nonreflection boundary |
|---|---|---|---|
| poly complex | v2 paths, faces, two 3-cell kinds | high-information relation tower | scalar/chain shadows do not recover tokens |
| fold | two ordered forest root changes | strict higher-relation composition | cycles and nonunits remain separate |
| object per dimension | path/relation/coherence degrees | dimension 3 splits into literal and Peiffer species | decoration remains necessary |
| ETP | invertible proof paths, supplied shells, structural action | transitive nonabelian `S3`; nested normalization | permutation image does not supply proof interiors |
| EML/action | additive/deck periods | two exact fold periods separated from `z` | exponentiation forgets decks |
| factor units | `F=5,G=7,t=-1,z=2` | composite tree unit visible in twisted map | root quotient forgets raw `F,G` |
| valuations | prime-exponent observer | `v2(z)=1` | forgets sign and exact tree gauge |
| roots | ordered `S3` local system | nested root transport | symmetric polynomial forgets monodromy |
| relation module | ordinary/twisted linearization | ranks, homology, coefficient sensitivity | zero column does not certify Peiffer law |
| crossed module | based face action and Peiffer quotient | functorial action coherence | no numeric realization selected |

## Observer registry

~~~text
typed v2 carrier
  |-- based path/face/shell words
  |-- free pre-crossed module --Peiffer quotient--> crossed module
  |-- ordinary relation module
  |-- right-Fox local-system module
  |-- ETP / root permutation actions
  |-- EML/action characters
  `-- factor units --> valuations/products
~~~

Seven exact observer separations show this is a branching poset.  Important
collisions include:

- valid Peiffer versus naïve commutator under ordinary linearization;
- different Peiffer pairs under the zero column;
- untyped wrong shell combination versus direct shell under chain closure;
- `GF` versus `FG` in commuting panels;
- `-1` versus `+1` under valuations;
- factor-slot changes under product;
- root permutations under symmetric data;
- deck shifts under exponentiation.

## Theorem registry

| id | promoted theorem | scope |
|---|---|---|
| NRC-1 | two-stage relative coherence transport | finite v2 typed two-stage forests |
| NRC-2 | adjacent-shell interchange | the recorded `R,S,D` pattern |
| NRC-3 | Peiffer transport | based presentation morphisms preserving boundary/action |
| NRC-4 | nested right-Fox shell composition | flat invertible coefficients, frozen convention |

Fourteen proof obligations pass.  No complete crossed resolution, nonzero
`pi2`, cyclic-fold theorem, nonunit theorem, or common adapter ontology is
promoted.

## Attack registry

| disposition | count |
|---|---:|
| total confirmed probes | 50 |
| typed-format rejections | 18 |
| crossed-module separations | 3 |
| twisted sentinels | 4 |
| observer collisions | 7 |
| covariance checks | 3 |
| constructive reopenings | 50 |
| theorem failures in scope | 0 |
| permanent dead ends | 0 |

High-value reopenings: actual identity modules, residual fold-cycle holonomy,
directed nonunit transport, nonflat defect data, componentwise descent,
Bockstein structure, convention-explicit Fox comparison, and typed higher
maps beyond chain closure.

## Clean-room registry

| item | value |
|---|---:|
| sealed input archives | 8 |
| independent reconstructions | 38 |
| matches | 38 |
| mismatches | 0 |
| campaign modules imported | 0 |
| campaign experiments executed | 0 |

## Preferred successor

Construct a genuine identity-module class which survives the Peiffer
quotient.  The seed

\[
\langle x\mid A:x, B:x\rangle
\]

has the spherical identity `A B^-1`.  Place its relators at different objects,
transport them through a nested forest, compare the class with universal
Peiffer elements, and compute the effect of attaching its 3-cell on the
universal-cover/Fox complex and algebraic 2-type.  Keep a fold cycle and a
nonunit arrow as controls, not as forced extensions of NRC-1 through NRC-4.

> **Freeze evidence, not ontology.**
