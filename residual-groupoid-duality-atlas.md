# Residual-groupoid and intrinsic-duality atlas

Status: companion map to Theory 45. Date: 2026-09-01.

## 1. Typed ladder

\[
\mathcal R
\xrightarrow{S}
(\mathcal R,S)
\xrightarrow{\widehat{\phantom{x}}}
\text{character sectors}
\xrightarrow{T}
\text{transfer system}
\xrightarrow{\mu,\operatorname{tr}}
\text{invariant}.
\]

| rung | required source | exact output | forbidden shortcut |
|---|---|---|---|
| residual | declared loss/quotient | fibre, homology, or groupoid | infer action from cardinality |
| structure | pairing, q, affine law, algebraic map, normal, marking, measure | typed observer/action | equate nonzero with canonical |
| dual | perfect pairing or retained character lines | Fourier sectors | identify (A\cong\widehat A) abstractly |
| transfer | source correspondence/kernel | operator on declared functions | choose an arbitrary circulant |
| integration | compatible measure or finite trace | pushforward/periodic invariant | infer analytic convergence |

## 2. Residual groupoid panel

| quantity | result |
|---|---:|
| affine cyclic actions | 546 |
| free actions | 73 |
| actions with inertia | 473 |
| maximum components | 12 |

\[
|\operatorname{Orb}(x)|\,|G_x|=|G|,
\quad
|\pi_0[X/G]|=|G|^{-1}\sum_g|X^g|,
\quad
\sum_{[x]}|G_x|^{-1}=|X|/|G|.
\]

An observer descends exactly when orbit-constant. The groupoid supplies no
preferred nonconstant observer.

## 3. Integral ETP panel

| quantity | result |
|---|---:|
| integral complexes | 1,226 |
| coefficient records, (2\le N\le12) | 13,486 |
| nonzero Bocksteins | 1,440 |
| complexes with torsion (H_2) | 592 |

\[
0\to H_2(\mathbb Z)\otimes\mathbb Z/N
\to H_2(\mathbb Z/N)
\xrightarrow{\beta}H_1(\mathbb Z)[N]\to0,
\qquad
\beta[z]=[d\widetilde z/N].
\]

Strength gained: coefficient change and torsion are now native proof
operations.

Missing gate: a source-derived perfect pairing or quadratic refinement.

## 4. (X_A) affine panel

| quantity | result |
|---|---:|
| bounded (N,a) panels | 135 |
| linear orbits | 845 |
| same-order linear splits | 91 |

Absolute point:

\[
\lambda\mapsto u\lambda+c
\quad\Longrightarrow\quad
\text{full affine orbit is transitive}.
\]

Relative pair:

\[
(u\lambda_2+c)-(u\lambda_1+c)=u(\lambda_2-\lambda_1).
\]

Strength gained: a genuine relative invariant exists even while the absolute
action is unknown.

Missing gate: the complete topological self-equivalence action.

## 5. Discriminant and quadratic panel

| quantity | result |
|---|---:|
| even binary lattices | 120 |
| discriminant elements | 2,726 |
| abstract group signatures | 28 |
| group-plus-(q) signatures | 30 |
| nonconstant intrinsic weights | 120 |
| flat Fourier panels | 120 |

\[
A_L=L^\vee/L,
\qquad
b_L(x,y)=x^{\mathsf T}G^{-1}y\bmod\mathbb Z,
\qquad
q_L(x)=x^{\mathsf T}G^{-1}x\bmod2\mathbb Z.
\]

\[
w_L(x)=e^{\pi i q_L(x)},
\qquad
\widehat w_L(s)=e^{-\pi i q_L(s)}G(q_L),
\qquad |G(q_L)|^2=|A_L|.
\]

Strength gained: the lattice line now carries its own action, dual spectrum,
and unitary evolution.

Boundary: group type alone determines neither the perfect identification nor
the quadratic refinement.

## 6. Algebraic ramification panel

For ([\mathbb A^1/\mu_m]) of weight (w), set

\[
g=\gcd(m,w),\qquad r=m/g,
\qquad k[t]^{\mu_m}=k[t^r].
\]

| quantity | result |
|---|---:|
| quotient laboratories | 112 |
| tame records | 82 |
| wild records | 30 |
| nonreduced inertia records | 33 |
| tame multiplicities | 7 |

\[
L_{k[t]/k[t^r]}=[B\xrightarrow{rt^{r-1}}Bdt].
\]

| regime | output |
|---|---|
| (operatorname{char}k\nmid r) | ((r-1)[0]) |
| (operatorname{char}k\mid r) | persistent (H_{-1}) |

Strength gained: the former inertia analogy becomes an actual ramification
calculation on a declared algebraic map.

Boundary: origin inertia alone is not the divisor multiplicity.

## 7. Arithmetic reflection panel

| observer | fibres | split fibres | maximum orbits |
|---|---:|---:|---:|
| Gram | 372 | 34 | 2 |
| Gram + Smith | 386 | 20 | 2 |
| Gram + normal, unrestricted | 386 | 20 | 2 |
| Gram + normal, primitive rigid | 40 | 0 | 1 |

The primitive rigid locus contains 1,920 matrices. On it,

\[
(DD^{\mathsf T},[n_D]_{\pm S_3})
\]

is a conservative reflector of the marked signed-permutation orbit.

Strength gained: metric-plus-factor data recover an integral realization on
a proved substantial subcategory.

Boundary: extra Gram automorphisms obstruct the same argument globally;
discriminant data factor through Gram.

## 8. Profinite integration panel

| quantity | result |
|---|---:|
| primes | 2 |
| levels | 10 |
| bonding maps | 20 |
| cylinder indicators | 226 |
| continuous finite characters | 425 |
| nontrivial characters | 415 |

\[
(\pi_{kj})_*\mu_k=\mu_j,
\qquad
\int_{\mathbb Z_p}f\circ\pi_j\,d\mu
=p^{-j}\sum_{C_{p^j}}f.
\]

Strength gained: finite fold pushforward extends exactly to a nontrivial
inverse-limit measure and character calculus.

Boundary: cylinder Haar is not yet an oscillatory analytic path integral.

## 9. Transfer panel

| transfer family | records | exact result |
|---|---:|---|
| marked cyclic traces | 88 | spectral sum = closed-path count |
| tower intertwiners | 8 | pullback commutes with transfer |
| quadratic convolutions | 120 | normalized unitary |

\[
(A_nf)(x)=f(x+1)+f(x-1),
\qquad
\lambda_r=2\cos(2\pi r/n).
\]

\[
(T_Lf)(x)=\sum_y e^{\pi i q_L(y)}f(x+y),
\qquad
|A_L|^{-1/2}T_L\text{ unitary}.
\]

Strength gained: path counting and dynamics are now terminal operations on
source-derived action/measure structures, not analogies attached to a fibre.

Boundary: no general Ruelle, kneading, Lorenz, or Fredholm theorem is
claimed.

## 10. Candidate-free discovery panel

| typed family | records |
|---|---:|
| residual affine actions | 546 |
| integral ETP complexes | 1,226 |
| ETP coefficient records | 13,486 |
| (X_A) affine panels | 135 |
| discriminant modules | 120 |
| quadratic character panels | 120 |
| algebraic cotangent panels | 112 |
| arithmetic matrices | 15,024 |
| profinite bonds | 20 |
| profinite characters | 425 |
| periodic traces | 88 |
| tower intertwiners | 8 |
| quadratic transfers | 120 |
| **total** | **31,430** |

Candidate / score / target / shared signature: none.

## 11. Property intersection

Required conjunction:

\[
\text{typed residual}+
\text{source structure}+
\text{nonconstant observer}+
\text{naturality}+
\text{characters}+
\text{transfer/trace}+
\text{boundary}.
\]

| qualifier | unique contribution | common output |
|---|---|---|
| discriminant quadratic | perfect self-duality and intrinsic action | character-diagonal transfer |
| profinite character | compatible measure and inverse limit | character-diagonal transfer |

No winner is forced and no objectwise identification is asserted.

## 12. Lineage map

| lineage | residual object | added strength | next gate |
|---|---|---|---|
| poly/(X_A) | (Q_A^{\rm pinch}) torsor | relative affine observer | complete topological action |
| ETP | integral (H_2), Bockstein target | torsion and coefficient dynamics | source pairing/q |
| EML | branch and jet fibres | typed entry to action/transfer | natural correspondence |
| fold | quotient fibre | measure, transfer, trace | analytic completion where needed |
| factorization | arithmetic Gram fibre | primitive-rigid reflector | nonrigid classifier |
| object-per-dimension | derived residual by degree | Bockstein/cotangent placement | cross-lineage duality adapters |

## 13. Reflective r8 panel

| item | count |
|---|---:|
| total subjects | 33 |
| total constructors | 39 |
| new externally discharged | 15 |
| new candidate-only | 6 |
| new promotions | 13 |
| typed search routes | 257 |
| candidate-containing routes | 151 |
| hostile mutations rejected | 32 |

Candidates are visible; ingestion remains external.

## 14. Promotion panel

~~~text
theorem parts / forbidden extensions       24 / 24
adversarial attacks                       144 / 144
clean-room checks                           42 / 42
current literal records reconstructed          31,430
campaign imports in clean room                      0
historical Work replays                             0
~~~

## 15. Frontier panel

| reopening | required trigger |
|---|---|
| ETP intrinsic duality | source-derived perfect pairing and q |
| full (X_A) quotient | complete self-equivalence action |
| cross-lineage ramification | algebraic moduli plus cotangent comparison |
| global arithmetic reflection | larger theorem or first collision |
| analytic path integral | completion, convergence, oscillatory bounds |
| external dynamics | natural correspondence plus dynamical hypotheses |

> **Freeze evidence, not ontology.**
