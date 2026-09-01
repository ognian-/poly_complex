# Finite-cover metric atlas

Status: companion map to Theory 43. Date: 2026-09-01.

## 1. Common parameter panel

| datum | value |
|---|---|
| Laurent ring | \(R=\mathbb Z[z,z^{-1}]\) |
| local coordinate | \(q=z-1\) |
| action | \(A\in M_d(\mathbb Z/N)\) |
| module | \(M_A=(\mathbb Z/N^2)^d,\ q=NA\) |
| cover degree | \(m\ge1\) |
| cyclic shift | \(T_m\) |
| finite specialization | \(q\mapsto Q_m=T_m-I_m\) |
| finite cell ranks | \(m(1,2,d+1,2d,d)\) |
| declared unit metric | lifted cells orthonormal |

## 2. Two-ladder panel

\[
\begin{array}{ccccc}
\text{Laurent chain}&\to&\text{finite cyclic chain}&\to&
\text{Gram/Hodge}\cr
&&\downarrow&&\downarrow\cr
&&\text{torsion homology}&&\text{Fourier/minor shadows}
\end{array}
\]

\[
\text{three-skeleton}\to\Gamma(M_A)^d\text{-lift torsor}
\to\text{fixed cellular chain}.
\]

The rightmost forgetting is constant on the torsor; it is not a
classification map.

## 3. Finite-cover homology panel

| degree | integral homology | rational dimension |
|---:|---|---:|
| 0 | \(\mathbb Z\) | 1 |
| 1 | \(\mathbb Z\) | 1 |
| 2 | \(\operatorname{coker}(mNA:M_A\to M_A)\) | 0 |
| 3 | \(\ker(mNA:M_A\to M_A)\) | 0 |
| 4 | 0 | 0 |

The finite groups in degrees two and three have equal order. Quotient base
change is not flat, and rational circle homology does not imply integral
circle homology.

## 4. Hodge panel

\[
\Delta_k=D_{k+1}D_{k+1}^{\mathsf T}+D_k^{\mathsf T}D_k,
\qquad
\operatorname{tr}\Delta_k=|D_k|_F^2+|D_{k+1}|_F^2.
\]

| observer | status | retained boundary |
|---|---|---|
| nullity | \((1,1,0,0,0)\) | real homology only |
| nonzero spectrum | exact for declared Gram | presentation/metric dependent |
| moments 1–4 | exact finite invariants | not a complete global classifier |
| weighted Hodge | positive Grams allowed | nullity fixed, nonzero spectrum movable |
| Fourier blocks | \(q=\zeta-1\) | characteristic zero only |

## 5. Reversal and transport panel

| operation | chain map | unit-Hodge verdict |
|---|---|---|
| literal deck reversal | deck permutation \(J_m\) | orthogonal isometry |
| normalization to \(-A\) | Laurent unit/basis normalization | generally distorts |
| integral lift \(A\mapsto A+NB\) | block shear \(D_B\) | unit metric generally distorts |
| transported Gram | \(G' = F^{\mathsf T}GF\) | exact isometry |
| path reversal \(A\mapsto J_dAJ_d\) | signed path permutation | orthogonal isometry |

For \(m>1\), the standard-sign trace difference is

\[
4Nm(0,0,\operatorname{tr}(GA),
\operatorname{tr}(GA)+\operatorname{tr}A,\operatorname{tr}A).
\]

## 6. Candidate-free census panel

~~~text
rank-one actions                       135
rank-two raw actions                    97
rank-two similarity annotations         18
cover degrees                          2..8
discovery records                      1624
degree-one collapse controls            232
candidate / score / property filter    none / none / none
~~~

The raw rank-two matrices are retained because unit Hodge data does not
descend to similarity classes.

## 7. Residual symmetry panel

| field | persistent full-moment collision pairs | explanation in the bounded panel |
|---|---:|---|
| \(\mathbb F_2\) | 6 | path reversal |
| \(\mathbb F_3\) | 36 | path reversal |

Seventy-five all-rank controls verify the exact path-reversal isometry. The
bounded exhaustion is not an all-rank completeness theorem.

## 8. Selected \(\mathbb F_3\) observer panel

\[
A=\begin{pmatrix}0&1\\1&2\end{pmatrix},\qquad
B=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]

| observer | result |
|---|---|
| signed similarity | separated |
| finite \(H_2/H_3\) order, \(m=2,\ldots,8\) | collide |
| full unit trace vector, \(m=2,\ldots,8\) | collide |
| \(\operatorname{tr}(\Delta_2^2)\), \(m=2\) | \(199378\) vs \(195922\) |
| full \(\Gamma\) action | separated |
| normalized \(\pi_2\) | separated |
| Fitting evaluation at \(q=3\) | indices \(9\) vs \(27\) |

This is a higher-moment separator, not a complete spectral classification.

## 9. Rank-one CRT metric-gauge panel

\[
\operatorname{tr}\Delta_4
=m(N^4+2+N^2a^2+2Na),\qquad 0\le a<N, m>1.
\]

| pair at \(N=12\) | local trace pattern on \((4,3)\) | rigid local sign pattern |
|---|---|---|
| \((1,5)\) | \((=,\ne)\) | \((+,-)\) |
| \((1,7)\) | \((\ne,=)\) | \((-,+)\) |

The formula gives a canonical-chart witness of the sign cocycle. Transported
metrics erase the local mismatch; the global transport obstruction remains.

## 10. Cross-observer panel

| control | collision | separation |
|---|---|---|
| \(N=12\), \(a=1,5,7\) | finite torsion, scalar module/\(\Gamma\) profiles | canonical traces, normalized action, full Fitting, full \(\Gamma\) |
| Theory-42 \(\Gamma\)-pair | full \(\Gamma\) action; torsion at \(m=3,6\) | every frozen unit trace |
| selected metric pair | torsion and all first moments | second Hodge moment, \(\pi_2\), full \(\Gamma\), Fitting |

## 11. Factorization/Hodge bridge

\[
e_j(DD^{\mathsf T})
=\sum_{|I|=|J|=j}\det(D_{I,J})^2.
\]

| rows | Hodge/Gram | Fitting/entry ideal | lesson |
|---|---:|---|---|
| \((5,5)\), \((1,7)\) | both 50 | \((5)\), \((1)\) | Hodge does not reflect Fitting |
| \((1,1)\), \((1,2)\) | 2, 5 | both \((1)\) | Fitting does not reflect Hodge |

## 12. Typed metric panel

| type | primitive datum | characteristic loss |
|---|---|---|
| support graph | nonzero incidence | coefficients and fillers |
| algebraic support dual | column overlap | geometric duality/regularity |
| cellular Hodge | boundary plus Gram | torsion and attaching lift |
| Euclidean cell | embedded lengths/angles | operation meaning |
| abstract simplex | declared regular metric | original embedding |
| operation cost | directed computation | proof filler/topology |
| ETP proof metric | rewrite length/area | semantic Jacobian |
| EML jet pullback | semantic Jacobian plus output Gram | cellular incidence |

Thirteen adapters connect these types with declared loss. Only explicit Gram
transport authorizes an isometric fold reversal.

## 13. Attaching-lift panel

\[
0\to\Gamma(M_A)\to\pi_3(\widetilde Y_A)
\to H_3(\widetilde Y_A)\to0.
\]

| datum | value |
|---|---|
| one syzygy's lifts | \(\Gamma(M_A)\)-torsor |
| ordered \(d\)-tuple | \(\Gamma(M_A)^d\)-torsor |
| odd \(N\) order | \(N^{d^2(d+1)}\) |
| even \(N\) order | \(2^{d^2}N^{d^2(d+1)}\) |
| rank-one \(N=2,3,12\) | \(8,9,288\) raw lifts |
| chain/fixed-Gram observers | constant on the torsor |

The first legitimate extra datum is an attaching-lift orbit or a
self-equivalence-invariant cup/Hopf/Whitehead/Postnikov shadow. None has yet
been promoted inside the \(X_A\) family.

## 14. Hopf control panel

| space | cells | cellular boundaries | unit Hodge | cup square |
|---|---|---|---|---|
| \(S^2\vee S^4\) | \((1,0,1,0,1)\) | all zero | same | \(x^2=0\) |
| \(\mathbb{CP}^2\) | \((1,0,1,0,1)\) | all zero | same | \(x^2=y\) |

This proves that chain blindness can matter, not that the raw \(X_A\) lift
torsor classifies distinct homotopy types.

## 15. Reflective and evidence panel

~~~text
r6 constructors                       12
externally discharged                  11
candidate-only secondary constructor    1
promoted routes                         3
open external obligations               1
promoted theorem parts                  18
forbidden extensions                    18
adversarial attacks                  108 / 108
clean-room checks                     34 / 34
historical Work replays                  0
~~~

## 16. Reopening panel

1. find a nonconstant, self-equivalence-invariant attaching-lift shadow in
   the \(X_A\) family;
2. quotient the raw \(\Gamma(M_A)^d\)-torsor by the actual automorphism
   action;
3. classify residual orthogonal presentation symmetries beyond path
   reversal;
4. build torsion-sensitive analytic/Hodge observers;
5. compare spectral and determinantal strata functorially;
6. join EML jets and ETP proof fillers to secondary topology through typed
   adapters.

> **Freeze evidence, not ontology.**
