# Completed Categorical Fold Atlas

Status: Work 454 publication companion. Date: 2026-08-30.

## Core diagram

~~~text
                 categorical/factorization source
CC^-_II(End(K)) --------------------------------------+
       | Psi                                           |
       v                                               |
completed curved bars C                                |
       | q              ^ j                            |
       v                |                              |
twisted forms A=(Omega[[u]],dW wedge+u d)              |
       | r              ^ s                            |
       v                |                              |
Jac(W)[[u]] top forms H <---- pairing/Coxeter ----------+
~~~

Psi is a theorem-backed quasi-isomorphism. The pairs (q,j,H_q) and
(r,s,h_H) are explicit special deformation retracts.

## Carrier registry

| Carrier | Literal object | Differential | Key meaning |
|---|---|---|---|
| categorical source | second-kind negative-cyclic complex of End(K) | categorical b+uB | compact-generator source |
| completed bars C | product over normalized bar length, then [[u]] | b+beta_W+uB | poly/computational resolution |
| forms A | Omega_A[[u]] | dW wedge+u d | analytic comparison |
| Jacobian H | Jac(W)[[u]] dxdy | zero on top modes | finite semantic core |
| ker(q) | completed bar complement | inherited | bar/history fiber |
| j ker(r) | lifted exact-form complement | inherited | differential/HPL fiber |

## Map and homotopy registry

| Datum | Formula | Status | Retained boundary |
|---|---|---|---|
| categorical source | Psi=j sigma tr_nabla iota_* | quasi-isomorphism | no displayed chain inverse |
| factorial fold | q | strict continuous chain map | factorial normalization |
| factorial section | j=I(qI)^-1 | strict right inverse | coordinate-labelled |
| outer contraction | H_q=(1-jq)H | continuous special | contracts all of ker(q) |
| Jacobian fold | r | formal/HPL special | isolation gives finite rank |
| Jacobian section | s | strict on top modes | gauge-labelled witness |
| inner contraction | h_H | special | exact-form resolution |
| composite fold | P=rq | special | two-layer fiber |
| composite section | I=js | special | target inclusion |
| composite contraction | H_tot=H_q+jh_Hq | special | direct/pasted coherence |

## Nested-fold identities

~~~text
P I=id,
D H_tot+H_tot D=id-I P,
P H_tot=H_tot I=H_tot^2=0,
ker(rq)=ker(q) direct-sum j ker(r).
~~~

For any semantic automorphism T,

~~~text
Split_(rq)(T)=Split_q(Split_r(T)).
~~~

If U is a geometric lift, H_tot(U-Split_(rq)(T)) is its comparison
homotopy. The direct homotopy equals the pasted outer and inner homotopies.

## Completion registry

| Completion | Evidence | Not identified with |
|---|---|---|
| bar-length product | finite-band differential; every correction gains two lengths | direct-sum bars |
| u-adic | coefficientwise mixed-complex equations | analytic convergence |
| perturbation histories | virtual words in {f,u} | materialized exponential tree |
| second-kind Hochschild totalization | categorical theorem uses product over lengths | ordinary first-kind totalization |

## Pairing registry

| Fixture | Basis/rank | Residue determinant | Categorical relation |
|---|---:|---:|---|
| E6 | 1,y,y^2,x,xy,xy^2; rank 6 | -1/2985984 | eta_MF=-Res |
| A2 | 1,x; rank 2 | -1/36 | eta_MF=-Res |
| non-isolated x^3 | infinite | no isolated finite form | proper comparison not applicable |

The completed pullback has radical equal to the contracted fold fiber. The
factorial 1/2! normalization prevents an erroneous factor four.

## Symmetry correction registry

| Action | Exponents | Order | Characteristic polynomial | Meaning |
|---|---|---:|---|---|
| E6 T_weight | 7,10,1,11,2,5 mod 12 | 12 | t^6-t^5+t^3-t+1 | product monodromy |
| E6 C=-T_weight | 1,4,7,5,8,11 mod 12 | 12 | t^6+t^5-t^3+t+1 | suspended Coxeter |
| A2 raw | 5,1 mod 6 | 6 | — | product monodromy |
| A2 suspended | 2,4 mod 6 | 3 | — | Coxeter |

Work 452 supersedes only Work 451's raw-Coxeter nomenclature. Whole-carrier
continuity, equivariance, pairing preservation, split extension, and
comparison homotopy remain valid with C=-T_weight.

## Higher-cell registry

| Degree | Cell | Boundary | Constructor status |
|---:|---|---|---|
| 0 | bars/forms/Jacobian | none | supplied carriers |
| 1 | fold and section | source/target | chain maps |
| 2 | nested contraction | id versus IP | external dg rewrite:2 |
| 2 | lift comparison | geometric versus split lift | external dg rewrite:2 |
| 2 | mixed fu+uf | two coupled route defects | Work-438 filler |
| 3 | homotopy pasting | direct versus sequential homotopy | external dg rewrite:3 |

Frozen magma-term ETP receives no new constructor. Six of eight separate
mixed fu/uf equations fail, so the coupled cell is not decomposed.

## Lineage contribution registry

| Lineage | Common carrier contribution | Information retained in its fiber/port |
|---|---|---|
| poly/bar | completed local resolution and contraction | bar slots and colored histories |
| factorization | End(K), diagonal, higher products | Morita provenance |
| ETP | declared proof boundaries | path/signature/constructor provenance |
| EML_op | safe-real weighted macros and jets | occurrence derivatives |
| Work2/topology | monodromy, suspension, Coxeter | loop and polarization data |
| HDAG/fold | semantic release plus history fiber | alternative realization history |
| object-per-dimension | coherence-degree placement | carrier type remains a decoration |

## Guarded EML port

~~~text
t>0,
x(t)=exp(log(t)/3)x,
y(t)=exp(log(t)/4)y.
~~~

The first jet recovers the Euler weights and raw product-monodromy exponents.
It does not supply:

~~~text
a complex LogLift,
a deck class around t=0,
the one-fold suspension sign,
an EML-to-completed-bar chain map.
~~~

## Control registry

| Control | Survives | Fails or changes | Conclusion |
|---|---|---|---|
| reverse coordinate order | derived comparison | literal section | homotopy, not equality |
| A2 | full categorical closure | ranks and raw order | isolated mechanism is not E6-only |
| non-isolated x^3 | completed HKR SDR | finite Jacobi rank, proper MF, residue pairing | promotion boundary is categorical/proper |
| one split only | chain action | semantic order on all directions | expose every contracted layer |
| safe-real EML | local Euler jet | loop and suspension | analytic and topological adapters differ |

## Closed Theory-29 frontiers

~~~text
completed HKR kernel contraction,
categorical cyclic Morita source,
categorical pairing,
whole-carrier symmetry,
coordinate-order internal homotopy.
~~~

## Open ports

| Port | Required witness |
|---|---|
| explicit inverse to Psi | corrected End(K) cycles and chain inverse/homotopy |
| complex EML | LogLift, deck transport, branch-compatible comparison |
| rapid decay | global thimbles and analytic continuation |
| parametric isolated theorem | hypotheses and construction beyond E6/A2 |
| non-isolated replacement | nonproper/relative cyclic carrier and pairing |
| local move theory | generators and coherences for semantic equivalence |

> **Freeze evidence, not ontology.**

