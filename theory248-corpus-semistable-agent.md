# Theory 248 corpus/semistable exact-source advisory packet

This is a fresh, read-only source audit, not an atlas adjudication. It tests
whether the Theory 247 quotient-graph divisor can travel through a **same-family**
relative Ran join and then acquire a filtered-period/higher-Chow regulator or
an oriented semistable ray-to-exceptional-Chow coordinate. Result: Ran supplies
a genuine relative *join operation over the split-sum locus*, but none of the
read sources supplies the deforming graph divisor, a labelled local-ray map, or
their comparison. `automatic_promotions=0`.

## Pins and authority

The campaign plan pins baseline commit
`12fbde9c2298d8b31d03dc9b580a12475364ad7c`; my read-time repository
HEAD was `75754e47fe3229cee88bec7ee825f8064b40c169`, with the untracked
`theory248-plan.md` belonging to the main campaign. The Wave 33 mirror input
`../poly-assist/wave-33.md` has SHA-256
`e88851e400d890c6823c1f138b272da16809ab78c2f75e3c1fb295ff5ff92b9d`.
The governing records read here were `theory247.md` (SHA-256
`d3c6f62f4f4075767b98ca5ab792d7a99d120ed601be6a6af71dcf6cfc1175e6`),
`theory247-explicit-correspondence.md`
(`6161524e9cf1098aea32b0545222a2adf3a2b121c093ce4b2459a0c06f8d1835`),
`theory247-semistable-coordinate.md`
(`df3030afbebb5353669a18e78efa12c2a22bf9cdf54be4fd6c99de056d2ad45c`),
and `theory247-higher-chow-and-loci.md`
(`58f6a4f97e0f0a6dc84acc084a7c7b70a9c2770332a216c437cb71b428322000`).
The plan itself had read-time SHA-256
`0c16a8d7592bffcc3434ce36f71241a55e717a28b16cf2f099108304531ef5c1`.
These are provenance, not theorem authority. No mirror file was changed.

Primary sources inspected (archive SHA-256 values refer to mirrored
`source.tar`, except Ran's official PDF):

| Source | Exact pin and source location | Usable statement, not a promotion |
|---|---|---|
| [Ran, *Cycles on Fermat hypersurfaces*](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf), *Compositio Math.* 42 (1981), 121–142 | Official Numdam PDF SHA-256 `08c4cbca70f29db6b9c1474760712cd2ec7c6473cf3eb0f7753b3af6f2acdc2d`; §4, pp. 138–141, especially Theorem 4.8 | The geometric join uses an incidence/\(\mathbf P^1\)-bundle; algebraic factors give algebraic joins. Its primitive-homology map globalizes to local systems over products of universal smooth factor-hypersurface spaces, and is injective. It does **not** construct a deforming factor divisor. |
| [Kerr–Lewis–Müller-Stach I](https://arxiv.org/abs/math/0409116v1) | `math-0409116v1/source/AJKLM.tex`, lines 1083–1150; `00e2648e24e7752d4d15ea8db7e49895f56c3c0c9b24e054b76ceafb2a41cbd6` | Cubical higher-Chow-to-Deligne map of complexes and product compatibility on smooth complex varieties. |
| [Kerr–Lewis II](https://arxiv.org/abs/math/0611333v1) | `math-0611333v1/source/AJ2.tex`, §§8.1–8.3, especially lines 2420–2465 and 2595–2645; `dea0fe9da400facb7f28233ac733bfe84b3bbe238b2cf1ca014eec2fc0a4015a` | Rational motivic/Deligne map for a **smooth complete \(X\)** paired with a **complete normal-crossings divisor \(V\) with smooth components**, using cycles meeting all faces properly and a double-complex regulator. Its “relative” means a pair \((X,V)\), not an automatic deformation of cycles over an octic parameter base. |
| [Nemoto–Sato](https://arxiv.org/abs/2509.05569v1) | `2509.05569v1/source/main.tex`, introduction and Theorem `mainintro`; `2c89ba66a8a1f227eaaf45da7441710da141b0949f26d6a15b47115854ecf79f` | Explicit families in \(CH^2(S_t,1)\) with nonzero transcendental regulator on a very general resolved cyclic-cover surface, for \(N\ne2\), \(0<A<N\), \(\gcd(N,A)=1\), and \((N+1)/3\le A\le(2N-1)/3\). |
| [Azouri–Jacobsen](https://arxiv.org/abs/2510.12762v1), with [Azouri's survey](https://arxiv.org/abs/2511.07668v1) | Original `2510.12762v1/picard-lefschetz.tex`, Def. `qhomogeneoussingularity`, Prop. `qhomogeneousssred`, Thm. `abstractPL`; `92494772421df9a5540574d3697e00eea0e794f422caa050c7ecac9626d5aed1`. Survey `2511.07668v1/Ran_Azouri_-_PCMI_talk_arxiv.tex` §§2,4; `d3ad4829e78da2cf045642942bd7dfb685b2f7d91d590bfb4ac3288d27b6e0e5` | A **rational unipotent motivic** variation factorization through the double locus after specified weighted semistable reduction. No integral, deck-labelled ray/Chow matrix. |
| [Fujisawa](https://arxiv.org/abs/1506.02271v2) | `1506.02271v2/arxiv.tex`, introduction lines 174–206 and 513–565; `34b1299123cc0cbba19a1d6676d2572948af6dcb19c07c6bb776d5a0c1f84e4b` | For a **proper semistable morphism from a Kähler manifold**, the constructed relative log-de Rham weight filtrations agree with relative monodromy weight filtrations; limiting variations are admissible. No integral orientation or algebraic cycle lift. |
| [Böhning–Graf von Bothmer–van Garrel](https://arxiv.org/abs/1911.08930v3) | `1911.08930v3/source/PrelogChowRingsRevision.tex`, Theorem `pSpecializationIntoChowPrelog` and §§5–6; `bd27d94f818fa5b0fa31bf1d2e587481d8b54e37eb86206ec73398573574e1b2` | For a **regular total space with reduced SNC fibre**, generic Chow classes specialize to prelog Chow; ramified base change without regularity needs the saturated/mod-torsion version. No converse. |
| [Brosnan–Pearlstein](https://arxiv.org/abs/0910.0628v3) | `0910.0628v3/source/extracted.tex`, introduction lines 260–304; `ceaa5020b3aef9ed3e019a39d3f732c7c274c6a43c3bac62525197f531bca4b6` | Algebraicity of the zero locus of an **already constructed admissible** normal function for a negative-weight integral variation over an algebraic base; it constructs neither the cycle nor the extension. |

## Receiver-local contact: relative graph–join versus relative period

On the fixed Fermat fibre, Theory 247 has
\(C:x^8+y^8=1\), \(D:X^8+Y^2=1\), a degree-eight quotient
\(\phi:C\to D\), and an automorphism \(j:D\to D\) exchanging the
\(\omega_1=dX/Y\), \(\omega_3=X^2dX/Y\) characters. The pullback of
\(\Gamma_j\) to \(C\times C'\), followed by a rational character
projector and the 3+3 join, produces the fixed-fibre residual surface.
This is receiver-local Theory 247 mathematics, not a claim from Ran.

Ran's §4 is stronger than a purely fixed-Fermat citation: with smooth
degree-eight plane curves \(C_b=\{F'_b=0\}\) and
\(C'_b=\{F''_b=0\}\), and the **same** ambient smooth family
\(X_b=\{F'_b(z_0,z_1,z_2)+F''_b(z_3,z_4,z_5)=0\}\), the incidence
\(\mathbf P^1\)-bundle over \(C_b\times C'_b\) maps algebraically to
\(X_b\). Ran explicitly globalizes its primitive-homology join as a
map of local systems over the two smooth-form parameter spaces (Theorem
4.8). Thus a *supplied* flat relative divisor \(Z_B\) on
\(C_B\times_B C'_B\) can be pulled to the relative join bundle and
properly pushed to a relative codimension-two cycle on \(X_B\);
fiberwise nonzero primitive classes stay nonzero along this split-sum
base. The last sentence is a conditional algebraic construction using
Ran's incidence map and flat/proper cycle operations; it is **not** a
source-produced \(Z_B\), nor a claim for nonsplit ambient deformations.

The missing input is precise: finite maps \(\phi_B:C_B\to D_B\) and
\(\phi'_B:C'_B\to D'_B\), a relative graph of an isomorphism or
correspondence \(j_B:D_B\dashrightarrow D'_B\) with the needed
off-diagonal differential component, a fibrewise proper/flat pullback
\(Z_B\), and a rational projector whose group action extends over
the **same** base. Those equations must coexist with
\(F_B=F'_B+F''_B\) and smoothness. Ran's local-system injection does
not supply any of them. The Theory 247 projector uses diagonal
\(\mu_8\)-automorphisms which a generic factor deformation loses; a
flat topological class can then cease to be of type \((2,2)\).

There is a degree-correct conditional regulator. Given the actual
relative surface \(A_B\) from such a divisor, the constant-unit class
\(A_B\cdot\{2\}\) restricts to \(CH^3(X_b,1)\) and has fibrewise
regulator \(\log(2)\,\mathrm{cl}(A_b)\) in
\(H^5_{\mathcal D}(X_b,\mathbf Q(3))\) by Kerr–Lewis–Müller-Stach I.
Theory 247 proves nonvanishing for a nonzero rational algebraic
\((2,2)\) class on its fixed smooth octic. For a genuinely varying
family one must still construct \(A_B\), specify the relative Deligne
object and normalizations, and compute a same-family filtered period.
Kerr–Lewis II's pair-relative double complex can receive a face-proper
cycle on a smooth SNC compactification, but does not create that cycle
or its Gauss–Manin comparison. The constant unit has zero localization
boundary, so it cannot be substituted for the collision uniformizer.

Nemoto–Sato is a strong **template**, not the missing graph family.
For \(N=8\) its admissible \(A\) are 3 and 5; the generic source
hypergeometric curve has four totally ramified branch points, hence
Riemann–Hurwitz gives \(2g-2=8(-2)+4(7)=12\), so \(g=7\).
The Fermat octic plane curve has \(g=21\). Direct curve-factor
isomorphism is excluded; a separately built correspondence or
degeneration, with regulator functoriality and nonvanishing checked
after the join, remains logically possible. The source's
\(36\varphi(8)\) very-general rank is on its own surfaces, not on the
Theory 247 join base or the collision fourfold.

## Semistable ray → exceptional Chow: exact limits

The selected local period is \(c_{mn}t^{3/2}\), so monodromy on the
original \(t\)-disc is \(-1\). After \(t=r^8\), it is \(c_{mn}r^{12}\)
and the deck generator \(r\mapsto\zeta_8r\) still acts by \(-1\).
Azouri–Jacobsen's original theorem is in rational **unipotent** nearby
motives and requires regular \(X\), flat quasi-projective \(f\), one
isolated (quasi-)homogeneous singularity and, for the weighted version,
the explicit divisibility, pairwise-coprimality and smooth weighted
hypersurface conditions of its definition. The local polynomial
\(x^2+\sum_{i=1}^4y_i^8\) has weights \((4,1,1,1,1)\), degree eight;
this is a plausible matched local model, not certification of every
chart in the chosen global weighted modification. Its factorization
through \(C=D_1\cap D_2\) controls rational monodromy variation;
it does not choose 64 oriented rays, identify the 49 quotient, or
produce a map to \(CH^2(D_1)\).

Fujisawa may label the rational \(W\)-filtration **after** a proper,
regular/reduced-SNC log-smooth Kähler model is verified. The prelog
source gives the arrow \(CH^2(X_\eta)\to CH^2_{\mathrm{prelog}}(X_0)\)
under regular-total-space hypotheses (or a saturated/mod-torsion
version after ramification), never a converse lift from an exceptional
prelog class. Neither source supplies the two dashed maps in Theory
247's cospan
\(R^{\mathrm{ray}}_{49}\dashrightarrow H^4_{\mathrm{lim}}(X_t,\mathbf Q(2))
\dashleftarrow\mathrm{Surv}_W(\mathrm{cl}(Q_+-Q_-))\).
The right-hand class must survive double-locus restriction and the
weight-spectral differential; the left map needs local-to-global
vanishing-cycle kernels, ray orientation and half-step \(\zeta_{16}\)
phase. Tate \((2\pi i)^2\), \(\mu_8\)-deck action, integrality and
2-primary saturation cannot be dropped by rationalizing the target.
The 49 fixed-phase rays are not asserted to form an invariant integral
sign lattice.

The ordinary codimension-two Abel–Jacobi comparison is a hostile
negative: for every smooth octic fourfold, weak Lefschetz gives
\(H^3(X_b,\mathbf Z)=0\), hence \(J^2(X_b)=0\). Brosnan–Pearlstein's
zero-locus theorem cannot detect this primitive \(H^4\) packet.
The \(CH^3(X_b,1)\) Deligne regulator instead uses \(H^4(X_b)(3)\),
so that negative control does **not** kill a degree-one higher-Chow
receiver; it merely leaves the relative class and admissibility
unconstructed.

## Hostile controls, one orthogonal surprise, reopening

* **Split versus nonsplit:** Ran's product parameter base has equations
  \(F'_b+F''_b\); an arbitrary mixed octic perturbation has no such
  same-object join. Even rebracketing Theory 245's 2+4 ordered-root
  collision as 3+3 (binary form plus one Fermat variable versus three
  Fermat variables) yields a relative *join*, not the Fermat
  \(\mu_8\)-quotient graph on its varying first curve.
* **Topological versus algebraic:** injectivity of Ran's local-system
  map transports a nonzero homology tensor, not the existence of a
  relative graph divisor or persistence of Hodge type. A transverse
  single-orbit IVHS tangent from Theory 247 is the cheapest local
  falsifier of an asserted flat algebraic spread.
* **Pair-relative versus base-relative:** Kerr–Lewis II's
  \((X,V)\) regulator needs proper face incidence and rational
  coefficients; it is not a family over an octic parameter and does
  not restore integral deck information.
* **Prelog versus lift:** double-locus compatibility is necessary for
  specializing an actual generic cycle, not sufficient to produce one.
  A deck-swapped ray or one nonzero double-locus differential falsifies
  a proposed labelled identification without contradicting any cited
  theorem.

**Orthogonal surprise (source-verified):** Ran's Theorem 4.8 already
places the join itself in a universal smooth **relative local system**.
The relative-join arrow is therefore not the bottleneck inside the
split-sum locus. The bottleneck is a compatible algebraic *input
correspondence* \(Z_B\); in the collision family, the same 3+3 join
geometry can survive while the hidden quotient automorphism and its
rational projector fail to deform. This separates a positive relative
operation from a missing relative residual cycle without declaring a
global no-go.

Best finite reopening packet: choose a one-parameter smooth split-sum
family through the Fermat point, write \(\phi_B,\phi'_B,j_B\) and the
projector as explicit relative equations (or prove one fails), check
flatness and one nonzero projected \(H^1\otimes H^1\) pairing, then join
and calculate one normalized \(CH^3(-,1)\) regulator/filtered period.
Only for a family meeting the ordered collision should one add the
regular semistable model, face-proper boundary, deck-equivariant
local-to-global ray and exceptional-class maps. None of those
unprovided inputs is inferred from source proximity.
