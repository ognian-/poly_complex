# Effective–residual metric atlas

Status: companion map to Theory 47. Date: 2026-09-01.

## 1. Core pattern

\[
\boxed{S\longleftrightarrow(E_q(S),R_q(S))\longrightarrow E_q(S).}
\]

| carrier | effective observer | reconstructing residual | exact gate |
|---|---|---|---|
| finite metric fold | shortest-path closure of fibre minima | labelled fibre-pair kernel / path switches | finite nonempty fibres |
| positive quadratic fold | Schur form | vertical Gram and coupling | positive vertical block, declared split |
| singular quadratic fold | generalized Schur form | harmonic kernel and coupling class | PSD source and range condition |
| cellular fold | boundary energy response | interior presentation and harmonic data | PSD cellular operator |
| local cell attachment | interface metric | symmetric defect form | typed interface map |
| integral factor | row Gram | lattice orbit and frame homogeneous fibre | fixed arithmetic action |
| lifted path | cost and composite transport | ordered word and face defects | reversible metric-compatible lifts |
| invariant metric | orbital kernel | declared isometric action | finite $H$-set |

The residual is the kernel of the observer in a typed sense; it is not
necessarily an algebraic kernel or a scalar.

## 2. Finite metric ladder

| level | retained data | conservative? | compositional? |
|---|---|---:|---:|
| labelled fibre kernel | every labelled source distance | yes | yes, by regrouping |
| path provenance | ordered cross-fibre legs and vertical switches | for the declared witness layer | yes |
| raw minima + minimizers | least fibre separation | no | only after valuation |
| path-closed quotient metric | effective released distance | no | yes |
| unlabelled profile / diameter | summary only | no | limited |

The phantom control has direct separation $8$, loose path value $2$,
charged value $8$, and forgotten vertical cost $6$.

## 3. Quadratic fold formulas

\[
A=G_{VV}^{-1}G_{VH},\qquad
G_{\rm eff}=G_{HH}-G_{HV}G_{VV}^{-1}G_{VH}.
\]

\[
\|(h,v)\|_G^2
=\|h\|_{G_{\rm eff}}^2+\|v+Ah\|_{G_{VV}}^2.
\]

| operation | effective law | residual law |
|---|---|---|
| nested elimination | staged Schur = direct Schur | $A_{M\oplus V}=(A_M,A_{VH}-A_{VM}A_M)^{\mathsf T}$ |
| section gauge $S$ | $G_{\rm eff}$ fixed | $A\mapsto A+S$ |
| block base change $(U,W)$ | $U^{\mathsf T}G_{\rm eff}U$ | $G_V\mapsto W^{\mathsf T}G_VW$, $A\mapsto W^{-1}AU$ |
| singularization | generalized Schur | $\ker G_V$ and $[A]$ modulo harmonic maps |
| determinant | $\det G_{\rm eff}$ | multiply by $\det G_V$ |

## 4. Cellular geometry

| construction | exact result | failed shortcut |
|---|---|---|
| graph Kron reduction | boundary energy and effective resistance preserved | interior reconstructed from response |
| discrete Morse collapse | incidence/homology preserved | impose unit metric on survivor |
| chain isomorphism | Hodge conjugacy after Gram pullback | unit Hodge invariance |
| subdivision | chain map exact; effective top metric transferred | unit refined/coarse metrics equal |
| simplex Gram | distances recover angles, faces, volume | local metric determines global curvature |
| interface defect | $\Delta_J=J^{\mathsf T}GJ-G_I$, congruence-covariant | scalar norm classifies mismatch |
| cone fan | defect $(6-n)\pi/3$ | curvature without incidence |

## 5. Arithmetic fibre

For $D\in\mathbb Z^{2\times3}$, $G=DD^{\mathsf T}$, and ambient signed
permutations $\Gamma$,

\[
\{\text{marked factors over }(G,[L_D]_\Gamma)\}
\cong\operatorname{Aut}_{\mathbb Z}(G)/H_D.
\]

| observer | bounded split fibres | global meaning |
|---|---:|---|
| Gram | 34 | real metric shadow only |
| Gram + Smith/minor summaries | 20 | bounded coincidence, not theorem |
| Gram + full unmarked lattice orbit | 20 visible | base of homogeneous frame fibre |
| full automorphism/stabilizer | 36 nontrivial | exact global fibre criterion |

Sixteen second markings lie outside the coordinate window.  The maximum
observed index is two, but no global bound is promoted.

## 6. Holonomy and incidence

\[
H_{012}=T_{02}^{-1}T_{12}T_{01},\qquad
H_{0123}=H_{023}H_{012}.
\]

| observer | values in the $D_4$ panel | does not determine |
|---|---:|---|
| scalar triangle excess | 8 | holonomy class |
| face holonomy conjugacy | 5 | scalar excess or route |
| outer holonomy | 8 group values | constituent face defects |
| ordered edge word | $8^m$ words | retained provenance layer |

Of 32,768 two-face assignments, 4,096 are outer-flat and only 512 are
facewise flat; 3,584 nonflat face pairs cancel.

## 7. Orbital metric and derived objects

For an isometric finite $H$-action,

\[
d(x,y)=\kappa([x,y]),qquad [x,y]\in H\backslash(X\times X).
\]

| finite metric panel | literal | orbital |
|---|---:|---:|
| Cayley assignments / realized metrics | 480 / 275 | 275 conservative tables |
| matrix entries | 21,011 | 1,416 coordinates |

For $C_n=R[X_n]$ with invariant $G_n$, all of
$d_n,d_n^\dagger,\Delta_n,\mathcal D$, and $\ker\Delta_n$ live in
same- or cross-degree orbital modules.  Incidence is still required:

| triangle attachment | harmonic dimensions | $\Delta_2$ |
|---|---|---:|
| no face, $k=0$ | $(1,1,1)$ | $0$ |
| face, $k=1$ | $(1,0,0)$ | $3$ |
| face, $k=2$ | $(1,0,0)$ | $12$ |

## 8. Orbital Schur square

\[
\begin{array}{ccc}
G&\xrightarrow{\rm Schur}&G_{\rm eff}\\
\downarrow\rm orbital&&\downarrow\rm orbital\\
\kappa_G&\xrightarrow{\rm orbital\ Schur}&\kappa_{\rm eff}.
\end{array}
\]

\[
\kappa_{\rm eff}
=\kappa_{RR}
-\kappa_{RV}\star\kappa_{VV}^{-1}\star\kappa_{VR}.
\]

| sector | panels | literal entries | orbital coordinates | failures |
|---|---:|---:|---:|---:|
| positive | 324 | included below | included below | 0 |
| singular range-compatible | 48 | included below | included below | 0 |
| total | 372 | 49,352 | 8,184 | 0 |

The singular row uses the invariant generalized inverse and retains the
coupling modulo the harmonic kernel.  Non-$H$-stable splittings and failed
range conditions are outside the theorem.

## 9. Lineage map

| lineage | metric strength gained | indispensable nonmetric residual |
|---|---|---|
| poly | boundary response, local Gram, transferred Hodge | arithmetic decoration and attaching incidence |
| fold | finite, Schur, singular, nested, orbital composition | provenance/gauge/harmonic class |
| factorization | Gram as exact real shadow | integral lattice and frame fibre |
| object per dimension | degree metrics, adjoints, harmonics, face holonomy | signed cross-degree incidence |
| ETP | real Hodge/orbital operator layer | integral boundary, coefficients, Bockstein |
| EML | Jacobian pullback metric | value, domain, logarithm branch, higher jet |
| path | length plus transport | ordered route and local face defects |
| reflection | visibility of candidate kernels | external proof certificate |

## 10. Evidence map

| stage | sealed result |
|---|---:|
| charter levels | 12 |
| candidate-free typed families | 34 |
| literal records before comparison | 321,433 |
| property-query qualifiers | 2 complementary routes |
| promoted theorem parts / boundaries | 24 / 24 |
| adversarial attacks | 144 / 144 |
| clean-room compound checks | 43 / 43 |
| clean-room mathematical panels | 34,467 |
| historical Work replays | 0 |

## 11. Reopening map

| frontier | present obstruction | positive discharge |
|---|---|---|
| non-isometric fold calculus | local $\Delta_J$ has no general composition theorem | derive nested/gauge/incidence law for defect forms |
| metric-holonomy intersection | scalar and group defects coexist but are independent | construct a typed 2-connection or prove obstruction |
| arithmetic response | frame fibre has no Schur-like pushforward | define compatible arithmetic correspondences |
| ETP metric refinement | real Hodge misses torsion | construct coefficient-sensitive or derived metric object |
| EML higher metric jets | first pullback Gram misses branch | couple jet tower to covering/local-system residual |
| metric path integral | finite energy response lacks measure | supply oscillatory/positive measure and convergence |
| curvature in higher dimension | local Gram plus incidence is insufficiently normalized | choose carrier and prove a discrete curvature law |
| reflective defect search | candidate laws lack proof | use external positivity/congruence/incidence checker |

> **Freeze evidence, not ontology.**
