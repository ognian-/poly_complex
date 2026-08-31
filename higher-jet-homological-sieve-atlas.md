# Higher-Jet Homological Sieve and Quadratic Depth Atlas

Status: Work-579 synthesis. Date: 2026-08-31.

## Sieve architecture

~~~text
Laurent module / typed attachment
        |
        +-- q=0 value
        |
        +-- D_(p,1) first formal neighborhood
        |
        +-- D_(p,2), D_(p,3), ... higher neighborhoods
        |       dimensions + directional transition maps
        |
        +-- constructor F
                |
                +-- repeat the labelled tower on F(M)

difference  => obstruction under the declared observer
agreement   => candidate survival, unless reflection is proved in scope
~~~

The tower is a visibility instrument.  The external exact kernel proves the
claims nominated by it.

## Exact block panel

For (B_{a,m}=R/(a,q^m)) and
(D_{p,n}=\mathbb F_p[q]/(q^{n+1})):

| Residue characteristic | ((\dim H_0,\dim H_1,\dim H_2)) |
|---|---:|
| (p\ne a) | ((0,0,0)) |
| (p=a) | ((t,2t,t)), (t=\min(m,n+1)) |

The adjacent map (n\to n-1) has ranks

\[
(\min(m,n),\ \min(m,n)+\min(m-1,n),\ \min(m-1,n)).
\]

~~~text
H0:       quotient projection, saturated rank min(m,n)
H1:       two differently behaving summands
H2:       top Tor may lose one rank
~~~

## Candidate-free census panel

| Frozen item | Value |
|---|---:|
| prime colours | (2,3) |
| blocks per colour | 2 |
| total length per colour | 6 |
| maximum block length | 5 |
| ordered objects | 25 |
| within-colour quotient objects | 9 |
| unordered quotient pairs | 36 |
| eligible delayed collisions | 1 |

Prime exchange is not a quotient.  No target pair or score occurs in the
census.

## Selected pair panel

\[
\begin{array}{c|cc}
&p=2&p=3\\ \hline
M&(4,2)&(3,3)\\
N&(3,3)&(4,2)
\end{array}
\]

| Observer | Result |
|---|---|
| underlying group | equal: ((\mathbb Z/2)^6\oplus(\mathbb Z/3)^6) |
| cardinality | equal: (46656) |
| reduced support | equal: (V(6,q)) |
| labelled jets through order 1 | equal |
| all aggregate jets and transitions | equal |
| labelled (q^3) quotients | exchanged (5/6) versus (6/5) |
| local annihilator/Fitt1 depth | different |
| Laurent modules | nonisomorphic |

## Reconstruction panel

\[
j_\lambda(k)=\sum_i\min(\lambda_i,k).
\]

~~~text
j(k)-j(k-1)              = number of blocks of length at least k
2j(k)-j(k-1)-j(k+1)      = number of blocks of length exactly k
~~~

Consequently:

| Category | Reflection horizon |
|---|---|
| block lengths at most (L) | profile through (q^L) |
| arbitrary finite block lengths | complete profile |
| arbitrary Laurent modules | not claimed |
| prime labels forgotten | not reflective |

All 271 partitions of totals at most twelve reconstruct.

## Arbitrary-delay panel

\[
\lambda_d=(d+2,d),\qquad \mu_d=(d+1,d+1).
\]

~~~text
through q^d:       equal
at q^(d+1):        different
swap across primes: nonisomorphic but every aggregate tower remains equal
~~~

No finite depth is uniformly complete when block lengths are unbounded.

## Quadratic depth-transform panel

For the selected pair, let (delta) be first separating jet order.

| Observer | (delta) |
|---|---:|
| source module | 2 |
| full two-primary (Gamma) | 1 |
| odd-primary (Gamma) | 0 |
| mod-two shadow of two-primary (Gamma) | (\infty) in the full profile |

~~~text
source depth 2
   | apply full Gamma at p=2
   v
depth 1 -- reduce mod 2 --> distinction erased

source depth 2
   | apply Gamma at odd p=3
   v
depth 0
~~~

The underlying quadratic group is equal on both sides:

\[
(\mathbb Z/4)^6\oplus(\mathbb Z/2)^{15}
\oplus(\mathbb Z/3)^{21}.
\]

Deck action, not the undecorated group, carries the separation.

## Two-primary Bockstein panel

| Quotient | ((4,2)) | ((3,3)) |
|---|---|---|
| modulo (q) | ((\mathbb Z/4)^2\oplus(\mathbb Z/2)^5) | same |
| modulo (q^2) | ((\mathbb Z/4)^3\oplus(\mathbb Z/2)^{10}) | ((\mathbb Z/4)^4\oplus(\mathbb Z/2)^9) |
| complete mod-two profile | (7,13,17,21,21) | same |

The distinction is in the exponent-four lift, not its vector-space shadow.

## Modular resonance panel

For the control pair ((3,1),(2,2)):

| Symmetric-square characteristic | Outcome |
|---|---|
| 3 | complete profiles coincide |
| 5 | profiles separate at order 1 |

Quadratic depth transport is characteristic-sensitive; “amplification” is
not a monotone universal law.

## Observer/constructor square

~~~text
M  --coarse observer-->  J_<=1(M)
|                         |
Gamma                     claimed equality
|                         |
v                         v
Gamma(M) ------------->   J_<=1(Gamma(M))

N follows the parallel square, but the lower outputs differ.
~~~

Coarse equivalence is not automatically a congruence under a later
constructor.  `stable_under` must be proved, not inferred.

## Object-per-dimension panel

| Axis | Meaning |
|---|---|
| topological degree | generators, relations/fillers, syzygy realizations |
| coefficient depth | value, tangent, higher formal neighborhoods |
| derived degree | tensor, first Tor, second Tor |
| constructor layer | source, quadratic image, reduced shadow |

These are compatible coordinates, not alternative names for one dimension.

## Unified-lineage panel

| Lineage | Higher-jet gain | Boundary retained |
|---|---|---|
| poly | root multiplicity from ((z-1)^m) | not all polynomial syntax |
| fold | generalized fixed-cycle filtration | orientation/sign may be forgotten |
| ETP | observer-relative lifting obstruction | no complete rewrite congruence |
| EML/action | finite derivative/action carrier | nonlinear germs and branches open |
| systems | Koszul solution/obstruction degrees | no general nonlinear solver |
| factorization | support versus labelled depth | factor data not full module |
| object-per-dimension | independent coefficient axis | no dimension collapse |
| Work2 topology | formal holonomy plus conditional (Gamma) layer | no realized (pi_3) yet |
| Whitehead | constructor depth transport | (Gamma) is not homology |
| reflection | scoped positive reflection | external authority remains |

## Reflective r3 panel

~~~text
reflects = true
    requires: nonempty scope + external obligation + trusted root

stable_under = {constructor}
    requires: one such obligation per constructor
~~~

The block profile reflects isomorphism only in the declared bounded block
category.  Its proved constructor stability is fold reversal
(q\mapsto-z^{-1}q).  No (Gamma)-stability is claimed.

## Evidence panel

| Layer | Frozen result |
|---|---:|
| exact kernel checks | 285 |
| census records | 9 |
| pair comparisons | 36 |
| partition reconstructions | 271 |
| sampled delay instances | 24 |
| lineage adapters | 10 |
| nonreflection panels | 13 |
| theorem parts | 12 |
| boundary attacks | 74 in 15 categories |
| clean-room checks | 37 |

## Constructive frontier panel

1. Replace one (q)-filtration by a ((p,q))-bifiltration using
   (R/(p^a,q^m)).
2. Classify modular resonances in symmetric and divided powers.
3. Build an actual CW realization before identifying computed (Gamma) with
   (pi_3).
4. Find nonsplit modules whose transition or extension data matters beyond
   dimensions.
5. Probe nonlinear EML cotangent germs and their domain/branch guards.
6. Add a dedicated r3 reconstruction opcode only after its mathematics is
   independently specified.
7. Keep metric/persistent crossings as a separate discovery lane.

> **Freeze evidence, not ontology.**
