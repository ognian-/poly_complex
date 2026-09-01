# Orientation-realization atlas

Status: companion map to Theory 42. Date: 2026-09-01.

## 1. Parameter panel

| datum | value |
|---|---|
| coefficient ring | \(R=\mathbb Z[z,z^{-1}]\) |
| local coordinate | \(q=z-1\) |
| modulus/rank | \(N\ge2,\ d\ge1\) |
| extension coordinate | \(A\in M_d(\mathbb Z/N)\) |
| module | \(M_A=(\mathbb Z/N^2)^d,\ q=NA\) |
| deck action | \(z=I+NA\) |
| marked classifier | similarity class \([A]\) |
| orientation-free classifier | signed class \([A]_\pm\) |

## 2. Exact ladder panel

\[
\begin{array}{ccccccc}
A&\to&(P_A,S_A)&\to&M_A&\to&[A]_\pm\\
&&\downarrow&&\downarrow&&\downarrow\\
&&X_A&\to&(\pi_2,\pi_3)&\leftarrow&\check H^0_{\rm sign}
\end{array}
\]

| step | exact statement | retained boundary |
|---|---|---|
| present | \(0\to R^d\to R^{2d}\to R^d\to M_A\to0\) | \(N\ge2,d\ge1\) |
| classify | \(M_A\cong M_B\iff A\sim B\) | displayed family |
| quotient | orientation-free \(2\)-type iff \(A\sim\pm B\) | not full CW converse |
| descend | global iff \(\bigcap_iS_i\ne\varnothing\) | full-space localization withheld |
| realize | finite \(4d+4\)-cell \(X_A\) | attaching lifts noncanonical |
| transport | \(\pi_3(X_A)=\Gamma(M_A)\) | no higher Postnikov claim |

## 3. Cell panel

| dimension | cells | role in the realized chain complex |
|---|---:|---|
| 0 | 1 | basepoint |
| 1 | 2 | \(\pi_1=\mathbb Z\) carrier and null companion |
| 2 | \(d+1\) | rank-\(d\) difference basis |
| 3 | \(2d\) | columns of \(P_A\), relations |
| 4 | \(d\) | columns of \(S_A\), spherical syzygies |
| total | \(4d+4\) | finite CW realization |

\[
H_4=H_3=H_1=0,\qquad H_2=M_A,\qquad
\pi_3=\Gamma(M_A).
\]

## 4. Orientation/descent panel

For each prime-power CRT component \(Q_i\),

\[
S_i(A,B)=\{\varepsilon:B_i\sim\varepsilon A_i\}.
\]

| local data | global result |
|---|---|
| some \(S_i=\varnothing\) | no local equivalence at that component |
| all nonempty, common sign exists | global orientation-free equivalence |
| all singleton, signs nonconstant | nonzero \(\widetilde H^0\) obstruction |
| \(s\) rigid active factors | \(2^{s-1}-1\) nonzero defects |

## 5. Candidate-free discovery panel

~~~text
frozen moduli                    2..30
raw ordered unit pairs           3889
quotient objects                 1111
eligible local/global failures     30
eligible moduli                     7
first modulus                      12
winners                       (1,5), (1,7)
candidate/score in grammar      none / none
~~~

## 6. Quadratic panel

| parity | diagonal summands | cross summands | action |
|---|---|---|---|
| \(N\) odd | \(d\) copies of \(\mathbb Z/N^2\) | \(\binom d2\) copies of \(\mathbb Z/N^2\) | \(I+NL_A\) |
| \(N\) even | \(d\) copies of \(\mathbb Z/2N^2\) | \(\binom d2\) copies of \(\mathbb Z/N^2\) | \(I+NL_A+N^2D_{\bar A}\) |

\[
L_A=A\odot1+1\odot A.
\]

The parity term acts only from diagonal generators to diagonal generators.

## 7. \(N=12\) observer panel

| observer | \(a=1,5,7\) |
|---|---|
| scalar \(q\)-profile on \(M_a\) | all equal |
| normalized \(\beta\) | all distinct |
| \(\sqrt{\operatorname{Fitt}_0}\) | all \((6,q)\) |
| full \(\operatorname{Fitt}_0\) | \((144,q-12a)\), distinct |
| scalar \(q\)-profile on \(\Gamma(M_a)\) | all equal |
| full \(\Gamma\) multiplier | \(169,265,25\), distinct |
| orientation-free \(\pi_2\) | both selected pairs distinct |

## 8. Branch panel

\[
\left(\prod_iC_i\right)/\Delta(\mathbb Z/2)
\to\prod_i(C_i/(\mathbb Z/2)).
\]

| modulus | local orientation types | global orbits | double fibres |
|---:|---:|---:|---:|
| 6 | 48 | 48 | 0 |
| 12 | 176 | 200 | 24 |
| 15 | 144 | 192 | 48 |
| 20 | 396 | 468 | 72 |
| 21 | 256 | 352 | 96 |

Fibre degree is \(2^{k-1}\) over \(k\) chiral local factors. This is a
branch stratification, not yet an algebraic divisor.

## 9. Nonreflection panel

| map/observer | what it can retain | demonstrated loss |
|---|---|---|
| scalar \(q\)-profile | nilpotent depth/order | normalized action |
| radical Fitting support | reduced locus | thickness and branch splitting |
| full Fitting ideal | determinantal extension shadow | universal classification |
| scalar \(\Gamma\)-profile | quadratic image sizes | full action |
| full \(\Gamma\) action | quadratic transport | signed \(\pi_2\)-type |

The rank-two \(\mathbb F_3\) control maps eight signed source orbits to seven
signed quadratic-action orbits.

## 10. Lineage panel

| lineage | added strength | loss kept visible |
|---|---|---|
| poly | arbitrary-rank relation/syzygy schema | scalar \(\Phi\) not complete |
| factorization | full Fitting thickness | not a global classifier |
| fold | global-sign descent, branch fibres | local signs do not independently glue |
| ETP | proof cells and proof-among-proof cells | filler choice not canonical |
| EML/action | exact value/tangent/quadratic jet | nonlinear branch germ absent |
| systems | complete first resolution | solver/conditioning absent |
| object/dimension | \(2/3/4\) generator/relation/syzygy tower | no fixed operation ontology |
| Work2 | actual finite chirality and nonreflection | higher tower open |
| \(\Gamma\) | exact actual \(\pi_3\) transport | nonconservative |
| reflection | typed descent and realization paths | no self-certification |

## 11. Evidence panel

~~~text
promoted theorem parts          18
forbidden extensions            18
adversarial attacks            108 / 108
attack modes                      6
clean-room checks                74 / 74
campaign imports                  0
subprocess/network                0 / 0
historical work replays           0
~~~

## 12. Reopening panel

1. distinguish spherical attaching-lift choices by secondary invariants;
2. construct an algebraic moduli stack for the branch locus;
3. calculate the next Postnikov invariant and \(\pi_4\);
4. extend exact quadratic transport from \(N^2\) to \(N^e\);
5. replace rigid signs by groupoid-valued descent;
6. connect nonlinear EML branch germs to the recovered jets;
7. find conservative subcategories for Fitting and \(\Gamma\).

> **Freeze evidence, not ontology.**
