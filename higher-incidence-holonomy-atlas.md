# Higher-Incidence Holonomy Intersection Atlas

Status: Work 500 publication companion. Date: 2026-08-31.

## Frozen carrier

| datum | exact value |
|---|---|
| format | `Coh_poly/typed-two-complex/v1` |
| carrier | `Coh_poly/higher-incidence-intersection-carrier/v1` |
| archive SHA-256 | `b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21` |
| semantic digest | `e9e45c3ae6abc2c81c971f1e896263b17a29f0243b6e8b40bfa046d3e2fa0c18` |
| vertices / edges / faces | `7 / 9 / 3` |
| graph components / cycle rank | `2 / 4` |
| nested quotient | `7 -> 3 -> 2` |
| Work2 cells retrofitted | `0` |

The format retains oriented edges, ordered based attaching words, ordered
fold stages, typed adapter slots, provenance, and separate semantic and byte
seals.

## Geometry registry

~~~text
choice-a --choice--> history-port --history--> main-root
choice-b --choice--/                         (k,t,x,y loops)
choice-c ----------------choice-------------> main-root

choice-d ----------------choice-------------> side-root

faces at main-root:  k, [x,y], t^2
~~~

| feature | count | role |
|---|---:|---|
| choice-fold edges | 4 | first-stage presentation contraction |
| history-fold edges | 1 | second-stage contraction |
| core loops | 4 | retained holonomy generators |
| relation faces | 3 | killed, commuting, and torsion constraints |
| detached roots | 1 | independent release fiber |

All five fold edges form a forest.  No face word uses a fold edge.

## Ordinary topology registry

| invariant | exact value |
|---|---|
| `rank d1` | 5 |
| `rank d2` | 2 |
| `d1*d2` | zero |
| rational `(H2,H1,H0)` | `(1,2,2)` |
| integral `H0` | `Z^2` |
| integral `H1` | `Z^2 + Z/2` |
| integral `H2` | `Z` |
| Euler characteristic | 1 |
| main `pi1` | `Z^2 * Z/2` |

The commutator face has attaching length four and ordinary boundary zero.
Boundary matrices therefore do not replace based words.

## Twisted Fox registry

~~~text
fibers       column vectors
action       left representation
derivative   right Fox
rule         D_g(uv)=D_g(u)v+D_g(v)
identity     r-I=sum_g (g-I)D_g(r)
~~~

| core representation | flat | `(H2,H1,H0)` |
|---|---:|---:|
| trivial rank one | yes | `(1,2,1)` |
| free `x=2,y=3,t=1` | yes | `(0,0,0)` |
| sign `t=-1` | yes | `(2,2,0)` |
| torsion swap rank two | yes | `(3,4,1)` |
| mixed free diagonal plus swap | yes | exact, coefficient-dependent |
| `k!=1` | no | not assigned |
| `t^2!=1` | no | not assigned |
| `[x,y]!=1` | no | not assigned |

Exact gauge change, face reversal, and cyclic basepoint movement are
covariant.  A noncommuting `ABC=1` sentinel rejects left-prefix blocks.

## Nested forest registry

| statement | result |
|---|---|
| choice contraction | explicit `p0,i0,h0` |
| history contraction | explicit `p1,i1,h1` |
| composite projection/inclusion | equals direct contraction |
| composite homotopy | `h0 + i0,e h1 p0` |
| all forest transports | gauge to identity |
| noncommuting factor order | exposed |
| graph cycles collapsed | 0 |
| faces collapsed | 0 |
| independent release roots | 2 |

The forest is presentation redundancy only under the unit,
face-disjointness, and acyclicity hypotheses.  Its ordered paths remain
load-bearing in the explicit gauge.

## Representation normal form

For every group `Gamma`,

\[
\operatorname{Flat}_\Gamma(K_{main})/\operatorname{Gauge}
=
\{(A,B,S):AB=BA,\ S^2=1\}/\text{simultaneous conjugacy}.
\]

Equivalently this is

\[
\operatorname{Hom}(\mathbb Z^2*\mathbb Z/2,\Gamma)/\Gamma.
\]

| finite group | commuting ordered pairs | involutions | raw triples | gauge classes |
|---|---:|---:|---:|---:|
| `S2` | 4 | 2 | 8 | 8 |
| `S3` | 18 | 4 | 72 | 19 |
| `S4` | 120 | 10 | 1200 | 107 |

Orbit-size profiles:

~~~text
S2  1:8
S3  1:1, 2:4, 3:7, 6:7
S4  1:1, 3:7, 6:47, 8:4, 12:24, 24:24
~~~

## Abelian visibility registry

For an additive abelian group `A`,

\[
\operatorname{Hom}(\pi_1,A)=A^2\times A[2].
\]

| coefficient | character count | nonzero `t` visible |
|---|---:|---:|
| `Z/2` | 8 | yes |
| `Z/3` | 9 | no |
| `Z/4` | 32 | yes |
| `Z/5` | 25 | no |
| `Z/6` | 72 | yes |
| torsion-free additive group | free `A^2` | no |
| rational units | `(Q^x)^2 x {+1,-1}` | sign |
| prime valuations | free valuation shadow | no sign |

## Adapter registry

| lineage | carrier realization | proved gain | retained boundary |
|---|---|---|---|
| poly | based words and placement | retains nonabelian incidence before observation | face sum alone does not recover words |
| fold / HDAG | ordered face-disjoint whisker forest | presentation contraction preserves core holonomy and twisted homology | cycles and face-crossing edges are not collapsed |
| object per dimension | 0/1/2-cell relation degrees | literal transport and attaching-relation roles coexist | `H2` does not supply a 3-cell |
| ETP | proof permutation local system | flat nonabelian `D8` image, core `(4,5,1)` | directed repairs need not be invertible |
| EML | integer logarithmic deck character | free branch periods on `x,y` | exponentiation forgets deck number; domains remain |
| formal action | additive period character | exact/coboundary distinction and Laurent weights | no continuum action or measure theorem |
| factor units | rational-unit character | free unit holonomy and torsion sign | product does not reflect factor presentation |
| valuations | additive observer of units | detects prime exponents of `x,y` | kills `t=-1` |
| root permutation | involutive sheet transport | `t` records ordered-root monodromy | symmetric data forgets order |
| Work2 | predecessor degree-one forest | supplies the large exact nested-fold base case | archive has no higher cells |

## Strict information ladder

~~~text
free based word
    -> presented-group class
    -> typed representation
    -> valuation / additive / scalar shadow
    -> product, symmetric data, or released value
~~~

| collision | distinction lost |
|---|---|
| `xy` versus `yx` under a commutative character | free-word order |
| `[x,y]` versus empty exponent vector | attaching incidence |
| `[t,x]` under additive characters | nonabelian proof interaction |
| `t=-1` under prime valuation | torsion sign |
| `(6,35)` versus `(30,7)` | unit redistribution |
| `(r1,r2)` versus `(r2,r1)` | root sheet order |
| raw nested transports versus identity gauge | presentation frame |
| main versus main-plus-island parallel sections | disconnected release |

No displayed scalar observer reflects the full ladder.

## Selective relation probes

| face | equation | detects | often invisible to |
|---|---|---|---|
| `k` | `K=1` | killed-loop normalization | graph-only cycle census |
| `[x,y]` | `AB=BA` | nonabelian incidence | ordinary `d2`, abelian characters |
| `t²` | `S²=1` | 2-torsion / involution | torsion-free actions, sign valuations |

This selectivity is part of the carrier design.  The faces are not three
copies of one generic constraint.

## Attack registry

| rejected overextension | decisive witness | reopening datum |
|---|---|---|
| fold a graph cycle | fold self-loop retains possible holonomy | spanning tree plus residual chord |
| let faces cross folds unchanged | closed fold-edge face lies outside theorem | transported groupoid relator |
| allow nonunit tree transport | zero has no inverse frame | partial map / relation / correspondence |
| ignore path order | exact `ab != ba` | ordered path category |
| compare basepoints literally | `ab` and `ba` conjugate but unequal | based or conjugacy-aware semantics |
| swap Fox convention | `ABC=1` violates chain law | one frozen action/derivative convention |
| infer flatness from edge units | three independent nonflat faces | word-by-word face evaluation |
| let integers reflect torsion | `2t=0` forces integer `t=0` | torsion coefficients |
| let valuation reflect units | `v_p(-1)=0` | retain unit or root representation |
| promote directed repair | nonbijective proof map | category of directed morphisms |
| promote `H2` to coherence | no archived 3-cell | literal syzygy / 3-cell |
| identify measure and transport | labels `2,3` add to 5, multiply to 6 | typed pairing or action |
| merge disconnected roots | component count changes 2 to 1 | component-indexed release |
| recover word from boundary | commutator length 4, boundary 0 | retain attaching word |
| choose one scalar ontology | seven exact observer collisions | typed adapter family |

Twenty-five exact attacks passed across fifteen categories.  Six excluded
directions remain explicitly reopenable; none is frozen as permanently dead.

## Clean-room registry

The standard-library clean derivation reads only the frozen archive and
imports no campaign module or prior report.  It independently recovers:

~~~text
carrier                7 vertices, 9 edges, 3 faces
ordinary topology      H1=Z^2+Z/2, H2=Z
presentation           Z^2 * Z/2
nested quotient        7 -> 3 -> 2
finite gauge classes   S2:8, S3:19, S4:107
cyclic counts          8,9,32,25,72
twisted core profiles  (1,2,1), (0,0,0), (2,2,0), (1,1,0)
factor full profile    (1,1,1)
forest gauge           all five edges normalize; order exposed
ETP image              flat, nonabelian, order 8
~~~

## Unification map

~~~text
presentation incidence
       | nested forest gauge / fold
       v
core cycles + based attaching relations
       | typed representation
       v
flat transport moduli
       | nonreflecting observers
       +--> proof invariants
       +--> EML deck periods
       +--> formal action periods
       +--> factors and valuations
       +--> root monodromy
       +--> twisted homology
       +--> componentwise release.
~~~

## Preferred next frontier

Build a minimal typed 3-complex with one face crossing a fold forest and one
literal coherence 3-cell.  Derive the transported groupoid attaching word,
compare ordinary and Fox boundaries before and after relative collapse, and
test ETP, EML/action, factor/root, and poly observers on both sides.  This is
the shortest route from separated fold/core geometry to genuine interaction
between folds and relations among relations.

> **Freeze evidence, not ontology.**
