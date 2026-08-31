# Reflective Discovery and Prime-Switched Thickness Atlas

Status: Work-565 synthesis. Date: 2026-08-31.

## Reflective architecture

~~~text
typed subjects
    |
    v
derivations -- comparison cells -- observers with loss contracts
    |
    v
proof obligations
    |
    v
external exact kernel and pinned certificate roots
~~~

R1 records the layers.  R2 binds result digests and trusted roots.  Neither
format certifies itself or replaces carrier formats v1–v4.

## Proof-reification panel

~~~text
forest:      f;g;i_fg  ==  direct;i_dir  ==  g;f;i_gf
resolution:  P*s       ==  B*P*s         ==  0
~~~

Equality is typed by retained payload.  A syzygy remains different from an
actual (4)-cell.

## Census panel

| Item | Frozen value |
|---|---:|
| matrix shape | \(2\times3\) |
| nonzero entries | 4 |
| palette | \(1,2,3,q=z-1\) |
| admissible matrices | 3,072 |
| row/column quotient classes | 296 |
| property-qualified collision pairs | 5 |
| unique winner | \(H_{2,3},H_{3,2}\) |

No general \(GL\), sign, or orientation quotient is claimed.

## Prime-switched pair

\[
H_{a,b}=\begin{pmatrix}a&q&0\\0&b&q\end{pmatrix},
\qquad
\ker H_{a,b}=R(q^2,-aq,ab).
\]

\[
\operatorname{Fitt}_0(\operatorname{coker}H_{a,b})=(ab,aq,q^2).
\]

| Observer | \(H_{2,3}\) versus \(H_{3,2}\) |
|---|---|
| ordinary \(H_2,H_3,H_4\) | equal: \(\mathbb Z/6,\mathbb Z/6,0\) |
| reduced support | equal: \(V(2,q)\cup V(3,q)\) |
| every residue-field dimension | equal |
| total first-jet length | equal: 3 |
| prime-indexed first jets | different: \((2,1)\) versus \((1,2)\) |
| Fitting ideals | incomparable |
| Laurent cokernel modules | nonisomorphic |

## Exact separation panel

~~~text
D_2 = F_2[e]/e^2:
    (6,2q,q^2) -> 0
    3q          -> e != 0

D_3 = F_3[e]/e^2:
    (6,3q,q^2) -> 0
    2q          -> 2e != 0
~~~

The two quotient maps prove reciprocal ideal noncontainment.

## Distinct-prime family

For distinct primes \(r,s\):

\[
I_{r,s}=(rs,rq,q^2),
\qquad
I_{s,r}=(rs,sq,q^2).
\]

They have the same radical and field fibers but are incomparable.  Over
\(D_r\), the jets are \(D_r\) and \(D_r/(\varepsilon)\); over \(D_s\) they
swap.

## Observer ladder

~~~text
ordinary homology                 equal
all residue-field dimensions     equal
reduced determinantal support    equal
prime-indexed jets/local lengths different  <-- first obstruction
full Laurent module              different
~~~

Comparison cells at an upper level do not automatically lift through a lower,
finer observer.

## Bigrading panel

\[
(\text{cell degree},\text{ coefficient order})
\]

| Axis | Levels in the current fixture |
|---|---|
| cell degree | identities (2), fillers/relations (3), syzygy realization (4) |
| coefficient order | value (0), tangent/first jet (1), prospective higher jets (2+) |

The axes interact but do not coincide.

## Lineage panel

| Lineage | New strength | Retained boundary |
|---|---|---|
| poly | factor-to-column incidence | scalar products forget placement |
| fold | semilinear jet transport | orientation sign can be forgotten by length |
| Work2 | linearized residual holonomy | global histories are not recovered |
| ETP | observer-relative comparison cells | no complete congruence |
| EML/action | dual-number/Jacobian carrier | no branch or EML syntax identification |
| factor/prime/root | scheme thickness at labelled primes | Fitting does not reflect modules |
| object-per-dimension | cell/coefficient bigrading | the two axes are not one dimension |
| systems | residual response and sensitivity | nonlinear solution branches remain open |

## Reflective feedback panel

~~~text
old typed resolutions
  -> unseeded census
  -> coarse collision
  -> jet obstruction
  -> exact theorem
  -> prime family
  -> r2 proof complex
  -> r1 certificate-binding seam exposed and repaired additively
~~~

## Constructive reopening panel

1. Require a discharged obligation for every positive observer-reflection
   claim in r3.
2. Extend distinct primes to coprime squarefree blocks, then test primary
   multiplicities.
3. Build \(D_p^{(n)}=\mathbb F_p[q]/(q^{n+1})\) observers; first jets are not
   complete.
4. Compute \(\Gamma(\operatorname{coker}H_{r,s})\) and explicit Whitehead
   products.
5. Keep component-aware carrier v5 as an additive, orthogonal lane.

> **Freeze evidence, not ontology.**
