# Secondary-fibre and descent atlas

Status: companion map to Theory 44. Date: 2026-09-01.

## 1. Common calculus

| construction | exact form | boundary |
|---|---|---|
| strict fibre | \(f^{-1}(b)=e_0+\ker f\) | surjective homomorphism |
| observer descent | \(O=\bar O f\) iff \(O\) is fibre-constant | all fibres, not samples |
| orbit fibre | \(f^{-1}(b)/G_b\) | retain stabilizer/groupoid |
| nested fibre | \(0\to\ker f\to\ker(gf)\to\ker g\to0\) | both maps surjective |
| affine descent | \([c]\in H^1(G;K)\) | abelian torsor plus affine action |
| finite Fourier | nontrivial sectors vanish iff weight constant | supplied weight; origin covariance |
| fibre integral | \(q_!q^*=|K|\), \((rq)_!=r_!q_!\) | finite measure |

## 2. Lineage map

| lineage | fine object | coarse map | fibre | certified quotient |
|---|---|---|---|---|
| \(X_A\) | spherical four-cell lifts | Hurewicz/cellular boundary | \(\Gamma(M_A)^d\) | \(Q_A^{\rm pinch}=\operatorname{Ext}^1_R(B_2,\Gamma(M_A))\) |
| ETP | proof fillers | proof boundary/operation graph | \(\ker d_2\) | \(H_2=\ker d_2/\operatorname{im}d_3\) |
| EML branch | logarithm lift | positive jet or outer output | \(\mathbb Z\) deck torsor | outer exponential descends |
| EML jet | degree-four polynomial | \(r\)-jet | higher coefficients | kernel homology |
| metric/factorization | integral realization | real Gram | \(O(n)\)-homogeneous fibre | integral signed-permutation groupoid |
| CRT/fold | global orientation | local signed types | component signs | quotient by one diagonal sign |

## 3. \(X_A\) panel

\[
0\to\Gamma(M_A)\to\pi_3(\widetilde Y_A)\to H_3(\widetilde Y_A)\to0.
\]

\[
Q_A^{\rm pinch}
=
\operatorname{coker}\left[
\operatorname{Hom}_R(C_3,\Gamma(M_A))
\xrightarrow{S_A^*}
\operatorname{Hom}_R(H_3,\Gamma(M_A))
\right].
\]

\[
Q_{N,a}^{\rm pinch}\cong\mathbb Z/(N\gcd(N,a)).
\]

| control | raw lift order | pinch residue | conclusion |
|---|---:|---:|---|
| \(N=12,a=1\) | 288 | 12 | raw count largely absorbed |
| \(N=12,a=5\) | 288 | 12 | CRT distinction not recovered |
| \(N=12,a=7\) | 288 | 12 | deck action on residue trivial |
| \(S^2\), attach \(0/\eta\) | infinite Hopf kernel | \(\mathbb Z\) | cup square survives |
| \(S^2\vee S^3\), attach \(i_3+k\eta\) | infinite Hopf coordinate | \(0\) | \(3\)-cell pinch absorbs it |

Full self-equivalence quotient: open.

## 4. Derived-incidence panel

| subject | complex | residual degree | coefficient behavior |
|---|---|---|---|
| \(X_A\) | \(\operatorname{Hom}(C_3,K)\to\operatorname{Hom}(H_3,K)\) | cochain \(H^1\) | integral group-ring Ext |
| ETP | \(C_3\to C_2\to C_1\) | chain \(H_2\) | \(\mathbb F_2,\mathbb F_3\) controls |
| EML jet | \(P_{\le4}\to J^r\) | chain \(H_1=\ker\) | coefficient truncation |

Typed relation: common homology construction.

Forbidden collapse: equality of the three groups.

## 5. ETP panel

| field | complexes | \(H_2\)-dimension histogram \(0,1,2\) | nontrivial \(H_2\) |
|---|---:|---:|---:|
| \(\mathbb F_2\) | 144 | \(88,52,4\) | 56 |
| \(\mathbb F_3\) | 800 | \(632,164,4\) | 168 |

Minimal coherence separator:

\[
d_2=(0\;1),\qquad
d_3=0\ \text{versus}\ (1,0)^{\mathsf T},
\qquad
|H_2|=2\ \text{versus}\ 1.
\]

## 6. EML panel

| fibre | acting group | seen by | forgotten by |
|---|---|---|---|
| logarithm branches | \(\mathbb Z\) | EML value | every positive derivative |
| degree-four \(r\)-jet | higher coefficient vector space | full polynomial | \(r\)-jet |

\[
|\operatorname{Fib}(j^r)|=p^{4-r},
\qquad p\in\{2,3\},\quad0\le r\le3.
\]

\[
E(E(x,y;k),1)=\exp(e^x)/y,\qquad y\ne0.
\]

The last identity is an actual descent through the full logarithm torsor.

## 7. Gram/factorization panel

\[
DD^{\mathsf T}=EE^{\mathsf T}
\Longleftrightarrow
E=DQ,\quad Q\in O(n).
\]

| bounded panel | raw objects | Gram fibres | arithmetically split |
|---|---:|---:|---:|
| nonzero rows in \([-6,6]^2\) | 168 | 26 | 1 |
| nonzero rows in \([-3,3]^3\) | 342 | 18 | 1 |
| full-rank \(2\times3\), entries \([-2,2]\) | 15,024 | 372 | 34 |

First row separator:

\[
(-3,0,0)\leftrightarrow(-2,-2,-1),
\qquad
\|-\|^2=9,\quad
\gcd=3\leftrightarrow1,
\quad
|\mathrm{Stab}|=8\leftrightarrow2.
\]

Cauchy--Binet:

\[
\det(DD^{\mathsf T})=\sum_I\det(D_I)^2.
\]

Observer order:

\[
\text{integral orbit}
\longrightarrow
\text{Fitting/divisor data}
\longrightarrow
\text{real Gram volume}
\]

is nonreflecting at both arrows.

## 8. CRT/inertia panel

For \(k\) chiral components:

\[
\operatorname{Fib}
\cong(C_2)^k/\Delta C_2,
\qquad
|\operatorname{Fib}|=2^{k-1}.
\]

| stratum | diagonal stabilizer | two-component fibre degree |
|---|---:|---:|
| achiral, achiral | 2 | 1 |
| chiral, chiral | 1 | 2 |

Common with Gram: branch degree changes with inertia.

Not yet supplied: algebraic ramification divisor.

## 9. Fourier/path panel

\[
\widehat w_o(\chi)=\sum_t w(t)\overline{\chi(t)},
\qquad
\widehat w_{o+a}(\chi)=\chi(a)\widehat w_o(\chi).
\]

| finite controls | count |
|---|---:|
| cyclic orders | 11 |
| binary weights | 8,188 |
| subgroup/annihilator checks | 90,112 |
| origin/automorphism checks | 9,531 |
| convolution basis checks | 6,083 |

Interpretation:

- trivial sector = fibrewise sum;
- nontrivial sector = covariant variation of a supplied weight;
- uniform \(X_A\)/ETP weight = cancellation, not trivial fibre;
- convolution spectrum = conditional dynamics bridge.

## 10. Candidate-free discovery panel

| family | literal records |
|---|---:|
| \(X_A\) rank/Gamma | 22 |
| \(X_A\) deck | 77 |
| \(X_A\) pinch | 77 |
| ETP | 944 |
| EML jets | 1,100 |
| EML branches | 11 |
| Gram rows | 510 |
| CRT patterns | 62 |
| affine cyclic actions | 117 |
| character orders | 11 |
| binary weights | 8,188 |
| **total** | **11,119** |

Candidate / score / target property: none.

## 11. Tournament panel

| relation | status | exact boundary |
|---|---|---|
| loss--fibre--descent | primary exact schema | typed endpoints retained |
| derived incidence | exact adapter | degrees/rings not erased |
| inertia branch law | exact groupoid relation | no divisor claim |
| finite character descent | conditional exact calculus | supplied weight required |
| metric/factorization | exact refinement | Fitting nonconservative |
| universal secondary group | rejected | types differ |
| universal natural weight | live reopening | external derivation required |
| universal ramification divisor | live reopening | algebraic moduli required |

## 12. Reflective r7 panel

| item | count |
|---|---:|
| subjects | 16 |
| constructors | 18 |
| externally discharged | 15 |
| candidate-only | 3 |
| promotions | 13 |
| typed routes | 72 |
| candidate routes | 27 |
| hostile mutations rejected | 33 |

Candidate routes are visible.  Ingestion requires their subject-specific
external checker plus mathematical review.

## 13. Promotion panel

~~~text
theorem parts                       20
forbidden extensions                20
adversarial attacks                120 / 120
clean-room checks                   33 / 33
campaign imports in clean room       0
historical replays                   0
~~~

## 14. Frontier panel

| reopening | required trigger |
|---|---|
| full \(X_A\) orbit | remaining self-equivalence action |
| absolute \(X_A\) secondary | invariant and nonconstant pair |
| natural path weight | source-derived gauge-compatible action |
| ramification divisor | algebraic moduli plus multiplicities |
| integral ETP/Ext | torsion proof-complex model |
| analytic path integral | measure and convergence |
| arithmetic reflection | conservative subcategory/invariant |
| dynamics | natural transition or transfer kernel |

> **Freeze evidence, not ontology.**
