# Theory 247 — Wave 33 higher-Chow and Hodge-locus pilot

This packet rechecks Wave 33 against the **post-Theory-246** receiver, rather
than importing Wave 33's earlier Theory-243–245 dock judgments. The carrier
throughout the positive pilot is the fixed smooth Fermat octic fourfold
\(X=\{z_0^8+\cdots+z_5^8=0\}\subset\mathbf P^5\). All literature claims
below are pinned to the mirrored versions and official primary pages; the
mirror was read-only. Search suggestions and source theorems are not
automatically native constructions (`automatic_promotions=0`).

## A native but deliberately decomposable regulator calibration

Theory 246 constructs a nonzero integral plane-difference class
\(D=[A_+]-[A_-]\in CH^2(X)\), with \(A_\pm\) two root joins of the same
Fermat-surface line, and verifies \({\rm cl}(D)\ne0\) by its explicit
residue polynomial in [the nonsplit IVHS packet](theory246-nonsplit-ivhs.md).
Since \(2\) is a nowhere-vanishing constant rational function on each
plane, the Gersten/Bloch precycle

\[
\Xi_D=(A_+,2)-(A_-,2)=D\cdot\{2\}\in CH^3(X,1)
\tag{1}
\]

is **closed**: both divisor boundaries are zero. It is degree-correct:
a codimension-two subvariety equipped with a rational function represents
\(CH^3(X,1)\), not \(CH^2(X,1)\). The chain-level regulator of
[Kerr–Lewis–Müller-Stach I](https://arxiv.org/abs/math/0409116v1)
has target \(H^5_{\mathcal D}(X,\mathbf Q(3))\); its cup-product rule gives

\[
  {\rm reg}(\Xi_D)=\log(2)\,{\rm cl}(D)
  \quad\bmod\bigl(F^3H^4(X,\mathbf C)+H^4(X,\mathbf Q(3))\bigr).
\tag{2}
\]

This regulator is **nonzero**. Indeed \(H^5(X,\mathbf Q)=0\) by weak
Lefschetz and Poincaré duality, so the displayed quotient is the entire
Deligne target. Put \(x={\rm cl}(D)\in H^4(X,\mathbf Q(2))\cap H^{2,2}\).
It is real under complex conjugation; an element of
\(H^4(X,\mathbf Q(3))\) is anti-real. If \(\log(2)x=f+y\), with
\(f\in F^3\) and \(y\in H^4(X,\mathbf Q(3))\), comparison of the
\((2,2)\)-components gives \(\log(2)x=y^{2,2}\). Conjugation gives
\(\log(2)x=-y^{2,2}\), hence \(x=0\), contradicting Theory 246.
This argument works for any nonzero rational algebraic \((2,2)\) class
on this \(X\). Consequently, taking representatives for Theory 246's
5882 independent rational Hodge directions yields 5882 independent
**decomposable** classes of the form \(D_i\cdot\{2\}\) detected by this
Deligne regulator. This is an exact same-object calibration of the
regulator receiver, **not** a new solution of the Hodge conjecture:
the premise is that the \(D_i\) were already constructed on the special
Fermat fibre.

It does **not** fill Theory 241's ordered collision problem. A constant
unit has zero localization divisor, whereas the uniformizer \(r\) in
Theory 241 gives \(\partial(D\cdot\{r\})={\rm sp}(D)\) and a singular
relative branch. Nor does (1) give an *indecomposable* regulator; the
transcendental projection used by Nemoto–Sato deliberately kills such
decomposable classes. Native nonsplit spread, exceptional regulator
residue and the target-blowup map remain open.

There is a second, conditional but exactly typed bridge to Wave 33.
For either resolved join \(W\xrightarrow{j}X\),
\(W\xrightarrow{\pi}B\) of [Theory 246](theory246-same-x-period.md),
\(B\) is a smooth surface and \(W\) is a threefold. Hence

\[
  j_*\pi^*:CH^2(B,1)\longrightarrow CH^3(X,1),\qquad
  H^3_{\mathcal D}(B,\mathbf Q(2))\longrightarrow
  H^5_{\mathcal D}(X,\mathbf Q(3))
\tag{3}
\]

are dimension- and twist-correct higher-Chow and regulator maps,
compatible by regulator functoriality. This does **not** assert that a
source indecomposable class survives the pushforward, or that the
Nemoto–Sato surface is either of Theory 246's bases. It identifies the
precise missing inputs: a map/correspondence furnishing a class on
\(B\), and a nonzero post-join regulator calculation.

## Source transplants and hostile checks

| Wave lead | Verified usable content | Bound on transplantation |
|---|---|---|
| O-02, [Aguilar–Green–Griffiths, 2406.17118v1](https://arxiv.org/abs/2406.17118v1) | Defines infinitesimal variations of **mixed** Hodge structures and a Koszul-type extension invariant \(\delta e\); a second-order cubic-form invariant enters their Torelli analysis of Fano-threefold/K3 pairs. | Wave's alternate author attribution is wrong. This is not Theory 243's explicit octic Hessian, nor Theory 246's pure-class multiplication \(R_8R_{18}\to R_{26}\). A specified mixed extension on the same collision family and a comparison of derivatives are missing. |
| O-03, [Nemoto–Sato, 2509.05569v1](https://arxiv.org/abs/2509.05569v1), with [Sato's Kummer predecessor](https://arxiv.org/abs/2211.16109v4) | Genuine \(CH^2(S_t,1)\) cycles \(\sum(C_j,f_j)\) with \(\sum\operatorname{div}_{C_j}(f_j)=0\) and nonzero **transcendental** regulator for very general cyclic-cover surfaces. The 2025 rank lower bound is \(36\varphi(N)\), under its \(N,A\) hypotheses. | Not a cycle on the collision surface or either Fermat join base. For \(N=8\), admissible \(A=3,5\); each generic source hypergeometric curve is an eightfold cover of \(\mathbf P^1\) fully ramified at four points, genus \(1-8+4(8-1)/2=7\). A Fermat octic plane curve has genus 21. Thus direct *isomorphism* of curve factors is impossible; a correspondence or degeneration with regulator control remains possible but unbuilt. |
| O-04, [Movasati–Villaflor Loyola, 1705.00084v3](https://arxiv.org/abs/1705.00084v3) | Explicit normalized periods of Fermat linear cycles and a variational-Hodge theorem including surface row \((n,d,m)=(2,8,-1)\) for two disjoint lines. | The theorem applies on a Zariski dense open of its incidence locus and explicitly warns that this open **may exclude the Fermat point** (mirrored `source/main.tex:451`). Its surface period is a calibration, not Theory 246's fourfold period. |
| O-04b, [Aljovin–Movasati–Villaflor Loyola, 1711.02628v2](https://arxiv.org/abs/1711.02628v2) | Smith/elementary-divisor algorithm checks integral saturation of a supplied line-cycle lattice. | For the Fermat octic surface, the line span has 127 primitive rational directions while the rational primitive \((1,1)\) space has 175: a rank deficit of 48 cannot be repaired by Smith-normal-form saturation **within the line span**. The source's identification \(V_n^d=\) full integral Hodge lattice assumes \(d\) prime, \(d=4\), or \(\gcd(d,(n+1)!)=1\); \((n,d)=(2,8)\) meets none. Feed it a new nonline divisor list; do not read it as producing that list. |
| O-07, [Movasati, 1411.1766v2](https://arxiv.org/abs/1411.1766v2) | Near Fermat, every Hodge-locus component for octic fourfolds has codimension at least \(\binom{10}{8}-3^2=36\), achieved by the plane-containing locus. | A lower bound and one attaining family, not uniqueness of all codimension-36 components or existence of a nonsplit replacement cycle. Consistent with Theory 247's zero tangent for the *intersection* of all residual-class Hodge loci: intersections can have larger codimension than individual components. |
| O-12, [Kerr–Lewis–Müller-Stach I](https://arxiv.org/abs/math/0409116v1) and [Kerr–Lewis II](https://arxiv.org/abs/math/0611333v1) | I constructs a Bloch-cycle → Deligne-homology map on complexes for smooth quasiprojective varieties; II treats absolute-Hodge, relative and singular settings. Equation (1) is an actual input to I on smooth \(X\). | A *target complex* is not a native map from Theory 235's order-two DB character or the selected target blowup. II's relative/singular comparison is rational and does not recover the unresolved integral 2-primary boundary. Also \(CH^2(X,0)\) ordinary cycle products are not \(CH^2(X,1)\) higher cycles. |
| O-13, [Bouali, 2211.15317v1](https://arxiv.org/abs/2211.15317v1) | Source-scoped comparison of étale and complex Abel–Jacobi vanishing for higher cycles, plus arithmetic zero-locus statements under its hypotheses. | Needs a specified cycle/family over a suitable field and an actual étale AJ calculation; it does not define Theory 243's ray-to-Chow coordinate map. |
| O-14, [Dan–Kaur, 2506.13220v2](https://arxiv.org/abs/2506.13220v2) | Extended operational Chow and a Lefschetz \((1,1)\) statement on singular varieties, particularly isolated singularities. | The positive surjectivity result is \(p=1\), while the exceptional fourfold problem is codimension two. It cannot be used to promote \(CH^2\) effectivity. |
| O-15, [Bouali, 2401.03465v13](https://arxiv.org/abs/2401.03465v13) | A preprint asserting the full rational Hodge conjecture by degeneration; retain as a hostile proof-audit candidate. | No independent proof verification here. Classical integral torsion counterexamples do **not** refute the rational conjecture; no argument from this manuscript is promoted into the atlas without lemma-level review. |

The main coefficient and effectivity distinction is structural. The
Nemoto–Sato source's regulator is
\(CH^2(S,1)\to H^3_{\mathcal D}(S,\mathbf Q(2))\) and its
indecomposable quotient. Theory 241's collision boundary starts at
\(CH^3(U,1)\to CH^2(X_0)\), whose regulator is in Deligne degree five.
The join map (3) is a valid **degree-shift adapter**, but neither a
surface identification nor a nonzero transferred transcendental
regulator. The formal similarity of cyclic covering and Fermat exponents
does not remove the genus or family guards.

## Best next bounded tests

1. On the fixed Fermat \(X\), use (1) and the explicit period polynomial
   of Theory 246 to check the Deligne normalization in a single named
   basis coordinate; (2) already proves nonvanishing abstractly.
2. For an actual collision base or Fermat join base, find curves and
   rational functions \(\sum(E_i,f_i)\) with all divisors cancelling;
   then compute a regulator **after** (3). Merely copying a
   Nemoto–Sato cycle across non-isomorphic bases is rejected.
3. Supply a nonline Fermat-octic-surface divisor outside the 127-line
   span before running the 1711 Smith algorithm; it may then test
   saturation of an enlarged lattice, not create the 48 directions.
4. Compare an actual collision mixed extension with the
   Aguilar–Green–Griffiths \(\delta e\) complex, and separately compare
   the fixed-Fermat class response with Movasati's incidence loci. Do
   not conflate first-order mixed invariants, second-order obstruction,
   and the simultaneous residual-space annihilator.

Authority: (1)–(2) are receiver-local mathematical deductions using
Theory 246's nonzero class and the standard/Kerr–Lewis regulator product;
(3) is a typed functorial construction with **no** nonvanishing claim.
The table is pinned-source adjudication. No classical-Hodge benchmark
hard gate is discharged, no nonsplit class is constructed, and no
new assertion of integral saturation is made.
