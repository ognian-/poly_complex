# Bifiltered quadratic-realization atlas

Status: companion map to Theory 41. Date: 2026-08-31.

## 1. Exact observer panel

For \(C_{p,a,m}=R/(p^a,q^m)\), observed through
\((\mathbb Z/p^b)[q]/q^k\), set \(r=\min(a,b)\), \(s=\min(m,k)\):

| layer | exact output |
|---|---|
| ordinary quotient | \((\mathbb Z/p^r)^s\) |
| first Tor | \((\mathbb Z/p^r)^{2s}\) |
| second Tor | \((\mathbb Z/p^r)^s\) |
| scalar mixed observer | \(h(b,k)=\sum c(a,m)\min(a,b)\min(m,k)\) |
| survival table | \(\Delta_b\Delta_kh=\sum_{a\ge b,m\ge k}c(a,m)\) |
| exact multiplicity | second difference of the survival table |

The two axes and derived degree are independent.

## 2. Discovery panel

~~~text
frozen grammar             25 ordered / 9 quotient objects
all unordered pairs        36
marginal-collision pairs    3
latest-separation winners   1
candidate embedded          no
score embedded              no
~~~

Selected pair:

~~~text
M  depth 1: (4,2)    depth 2: (3,3)
N  depth 1: (3,3)    depth 2: (4,2)

mixed q powers        1   2   3   4   5
M, b=2                6  12  17  18  18
N, b=2                6  12  16  18  18
~~~

The separator is a one-step window at \(q^3\).

## 3. Split versus nonsplit panel

| category | complete scalar grid | missing datum |
|---|---|---|
| finite sums of \(R/(p^a,q^m)\) | reconstructs all block multiplicities | none inside category |
| \((\mathbb Z/9)^2,q=3A\) | depends only on \(\operatorname{rank}A\) | similarity class of \(A\) |

For the nonsplit family,

\[
\beta_q([x])=qx/3=A[x]
\]

is the normalized extension coordinate.

## 4. Four-view extension panel

| view of \(A\) | object | retained distinction |
|---|---|---|
| presentation | \(P_A,S_A\) | exact relations and syzygies |
| factorization | \(\operatorname{Fitt}_0,\det(qI-pA)\) | scheme thickness/characteristic shadow |
| transition | \(\beta_q=A\) | full similarity class in the scoped family |
| quadratic | \(L_A=A\odot1+1\odot A\) | induced pairwise/Whitehead interaction |
| topology | \(\pi_2=M_A,\pi_3=\Gamma(M_A)\) | realized deck-equivariant tower |

No row is globally declared to reflect all the others.

## 5. Characteristic panel

| coefficient | underlying \(\Gamma\) | scalar result | full-action result |
|---|---|---|---|
| odd \(p\) | \((\mathbb Z/p^2)^3\) | selected grids collide | nilpotent/semisimple split |
| \(p=3\) | \((\mathbb Z/9)^3\) | trace also collides | nilpotence index separates |
| \(p=5\) | \((\mathbb Z/25)^3\) | trace separates | actions separate |
| \(p=2\) | \(\mathbb Z/8^2\oplus\mathbb Z/4\) | full-depth \(q^1\) separates | image orders 4 versus 2 |

At every characteristic, visibility belongs to the pair
`(constructed object, chosen observer)`.

## 6. Cellular realization panel

~~~text
dimension 0   1 vertex
dimension 1   x,z
dimension 2   three repeated x-faces; H2 basis A-B, B-C
dimension 3   four columns of P_A
dimension 4   two spherical lifts of columns of S_A
total         12 cells
~~~

\[
0\to R^2\xrightarrow{S_A}R^4\xrightarrow{BP_A}R^3
\to R^2\to R\to0.
\]

| gate | result |
|---|---|
| chain products | zero |
| \(H_4(\widetilde X)\) | zero |
| \(H_3(\widetilde X)\) | zero |
| \(H_2(\widetilde X)\) | \(M_A\) |
| Whitehead consequence | \(\pi_3(X_A)=\Gamma(M_A)\) |

## 7. Object-per-dimension panel

~~~text
2-cell geometry       supplies free identity generators
3-cell geometry       imposes module relations
4-cell geometry       realizes relations among relations
cellular H3           removed by the 4-cells
quadratic pi3         survives as Gamma(pi2)
~~~

Dimension records relation degree here. It does not assign one universal
semantic operation to every dimension.

## 8. Lineage panel

| lineage | new exact strength | retained boundary |
|---|---|---|
| poly | matrix presentation and syzygy on a face basis | not scalar-\(\Phi\) completeness |
| factorization | Fitting/characteristic shadow of action | not arbitrary classification |
| fold | reversal of an actual \(\pi_2/\pi_3\) tower | scalar invariance is nonreflection |
| ETP | relations and spherical syzygy cells | no canonical filler |
| EML/action | value/linear/quadratic action tower | no nonlinear analytic theorem |
| systems | exact constraint-resolution contract | no preferred solver |
| object/dimension | literal 2/3/4 relation ladder | no fixed operation ontology |
| Work2 topology | finite realized deck-homotopy fragment | not full Postnikov data |
| \(\Gamma\) | actual \(\pi_3\), characteristic-sensitive | not a homology theory |
| reflection | obligated constructor square | no self-certification |

## 9. Evidence panel

~~~text
promoted theorem parts          17
forbidden extensions            16
adversarial attacks            108 / 108
attack categories               20
clean-room checks               61 / 61
campaign modules in clean room   0
subprocess/network calls         0 / 0
permanent dead ends              0
~~~

## 10. Constructive frontier panel

Primary reopening:

\[
P_A=[n^2I_d\mid qI_d-nA],\qquad
S_A=\begin{bmatrix}-(qI_d-nA)\\n^2I_d\end{bmatrix},
\]

with a predicted \(4d+4\)-cell realization for nonzero \(n\).

Parallel live lanes:

1. orientation-free homotopy inequivalence;
2. controlled nonsplit reconstruction;
3. higher-rank/higher-exponent quadratic transport;
4. the next Postnikov invariant;
5. nonlinear EML cotangent and branch transport.

These are reopenings, not frozen failures or promoted theorems.

> **Freeze evidence, not ontology.**
