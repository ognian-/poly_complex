# Theory 247 — semistable coordinate route: source scope and exact guards

This is a bounded receiver-local adjudication of Wave 33 O-01, O-05 and
O-11 against the same split-octic collision used in
[Theory 240](theory240-semistable.md) and the [Theory 243 period
frame](theory243-period-frame.md). It does **not** construct the missing
local-ray-to-exceptional-Chow coordinate map. The three papers are
source-verified target structures, not proofs of that map.

## Three source statements, kept separate

* [Azouri, arXiv:2511.07668v1](https://arxiv.org/abs/2511.07668)
  surveys the quadratic nearby-cycle Euler characteristic in
  \(GW(k)\) for quasi-homogeneous singularities and, in its §4,
  computes a monodromy variation factorization through the double
  locus of a two-branch semistable reduction. The displayed abstract
  Picard–Lefschetz statement is in **unipotent** \(DM_{\mathbf Q}\);
  the homogeneous formula is schematically
  \(-d\,\mathrm{var}=\beta(-1)\circ\alpha\) after its displayed
  identifications, with
  the quasi-homogeneous extension stated under its weighted setup.
  Source: pinned mirror
  `../poly-assist/sources/arxiv/2511.07668v1/Ran_Azouri_-_PCMI_talk_arxiv.tex`,
  §§3–4, especially lines 603–665; archive SHA-256
  `d3ad4829e78da2cf045642942bd7dfb685b2f7d91d590bfb4ac3288d27b6e0e5`.
  The paper does **not** supply the Borel–Moore Thom–Sebastiani map
  or an addressed 64-ray/49-Chow comparison.
* [Fujisawa, arXiv:1506.02271v2](https://arxiv.org/abs/1506.02271)
  proves that the constructed weight filtrations on relative log
  de Rham cohomology for a **proper semistable morphism from a Kähler
  manifold** agree with the monodromy weight filtrations, including
  relative filtrations for sub-degeneration index sets, and obtains
  admissible limiting variations. Source: pinned mirror
  `../poly-assist/sources/arxiv/1506.02271v2/arxiv.tex`, introduction
  lines 174–206 and 513–565; archive SHA-256
  `34b1299123cc0cbba19a1d6676d2572948af6dcb19c07c6bb776d5a0c1f84e4b`.
  This is a **rational, post-semistable normalization of weight**, not
  a canonical integral basis, ray orientation, square-root phase, or
  Chow-cycle lift. The chosen Theory 240 weighted modification must
  satisfy the theorem's regular/reduced-SNC/Kähler hypotheses on the
  actual proper model; the source does not verify those charts for us.
* [Brosnan–Pearlstein, arXiv:0910.0628v3](https://arxiv.org/abs/0910.0628)
  proves that the zero locus of an **already constructed admissible
  normal function** is algebraic over an algebraic base. The input is
  an extension by a negative-weight integral variation; no normal
  function, Chow class, or double-locus kernel is produced by the
  theorem. Source: pinned mirror
  `../poly-assist/sources/arxiv/0910.0628v3/source/extracted.tex`,
  introduction lines 255–304; archive SHA-256
  `ceaa5020b3aef9ed3e019a39d3f732c7c274c6a43c3bac62525197f531bca4b6`.

## Exact monodromy and torsion hostile test

The local polynomial is \(f=x^2+\sum_{i=1}^4y_i^8\). The selected
49-dimensional Jacobian-form/period packet lies inside the 301-dimensional
\(-1\)-eigenspace of local monodromy; its addressed periods are
\(J_{mn}(t)=c_{mn}t^{3/2}\) with the nonzero cyclotomic constants of
[Theory 243](theory243-period-frame.md). On a positive loop in
\(t\), the period acquires \(e^{3\pi i}=-1\). Thus applying a
**unipotent-only** nearby-cycle receiver directly on the original
\(t\)-disc cannot identify this selected packet: its eigenvalue is
not one. This is a scope obstruction, not a counterexample to Azouri.

Theory 240 instead uses \(t=r^8\). Then \(t^{3/2}=r^{12}\), and
the deck generator \(g:r\mapsto\zeta_8r\) acts by
\(\zeta_8^{12}=-1\). Equivalently, on the ordered double cover
\(t=s^2\), the same period is \(s^3\) and changes sign under
\(s\mapsto-s\). After base change, monodromy around the new base
can be unipotent, **provided the deck representation is retained as
additional data**. Azouri's rational unipotent factorization can be
used as a structural target for that equivariant comparison, but it
does not itself supply the deck-labelled integral realization.

There is an elementary exact **model** reason not to discard the deck
label. **If** an integral lattice \(L\cong\mathbf Z^{49}\) carrying
the selected character packet is constructed and \(g\) acts on it as
\(-I\), then
\[
L^{\langle g\rangle}=0,
\qquad
L_{\langle g\rangle}=L/(g-1)L\cong(\mathbf Z/2)^{49},
\qquad
(L\otimes\mathbf Q)_{\langle g\rangle}=0.                 \tag{1}
\]
Consequently an equivariant rational map from such a sign packet to a
receiver on which the deck action has been set to the identity must
vanish. The \((\mathbf Z/2)^{49}\) in (1) is the **coinvariant of a
hypothetical integral sign module**, not an assertion that the 64
geometric rays already contain an invariant integral rank-49
sublattice or that the full nearby/Chow comparison has exactly that
torsion. A geometric loop can move the other ray phases, so the
fixed-phase 64-ray selection need not itself be deck invariant.
Saturation and the double-locus differential still matter. This models why the
orientation/deck/2-primary guards in Theory 243 are mathematical, not
administrative. Nor does the \(GW(\mathbf C)\) conductor number repair
the loss: over the algebraically closed base \(\mathbf C\),
\(GW(\mathbf C)\cong\mathbf Z\) by rank. An arithmetic quadratic
refinement would require a specified nonclosed field model and its
realization map.

## Normal functions do not read this middle class directly

For every smooth octic fourfold \(X_t\subset\mathbf P^5\), weak
Lefschetz gives
\[
H^3(X_t,\mathbf Z)=H^3(\mathbf P^5,\mathbf Z)=0.       \tag{2}
\]
The ordinary Abel–Jacobi target of a homologically trivial
codimension-two cycle is
\(J^2(X_t)=H^3(X_t,\mathbf C)/(F^2H^3+H^3(X_t,\mathbf Z(2)))\),
hence is zero. Moreover, the rank-49 exceptional/plane-difference
classes under study have **nonzero** primitive \(H^4\) classes, so
they are not themselves inputs to this homologically-trivial AJ map.
Even a difference of homologous cycles would have identically zero
ordinary AJ on the smooth fourfold fibres. This exact same-carrier
test rules out using the Brosnan–Pearlstein zero-locus theorem as the
missing detector of the 49-dimensional primitive class or its
double-locus kernel.

The correct negative-weight variation for a putative ordinary
codimension-two AJ class is \(R^3\pi_*\mathbf Z(2)\), of weight
\(3-4=-1\), **not** weight \(3\) changed to \(-3\) by dualization.
Here it is the zero variation by (2). A different, potentially useful
route would first construct an admissible normal function from a
**relative/open, higher-Chow, or singular central-fibre** regulator
with a nonzero target variation, then check its admissibility and
whether its zero locus has a map to the desired Hodge/Chow defect.
That route is not supplied by O-05 or the present corpus packet.

## The remaining comparison is a guarded cospan

It would be misleading to draw a direct arrow from a real Milnor-fibre
ray to a central-fibre algebraic surface. They are different sorts.
The meaningful target diagram is a cospan, after the \(r^8\) base
change and with its \(\mu_8\)-deck character:
\[
\begin{array}{ccccc}
R^{\rm ray}_{49} &\dashrightarrow& H^4_{\rm lim}(X_t,\mathbf Q(2))
&\dashleftarrow&
\operatorname{Surv}_{W}(\operatorname{cl}(Q_+-Q_-))\\
&&\downarrow (W,F,\mathrm{periods})&&\uparrow\\
&&\text{same-family filtered receiver}&&CH^2(D_1)_{\mathbf Q}.
\end{array}                                                     \tag{3}
\]
The left dashed arrow requires an orientation-fixed local-to-global
vanishing-cycle map, including its kernel on 64 rays. The right
dashed arrow means that an exceptional class must pass the
double-locus gluing/weight-spectral-sequence differential before it
defines a limit-class coordinate; the known prelog compatibility and
rank-49 Gram are strong selected-packet evidence, not that full map.
Fujisawa constrains the \(W\)-label once (3) is constructed; Azouri
constrains a rational monodromy factorization; neither identifies the
two dashed arrows. The already source-pinned proper-nearby result of
[Theory 243's corpus audit](theory243-corpus.md) gives a same-family
structural bridge, but likewise no addressed matrix.

The cheapest native test is one deck-equivariant, orientation-fixed
pairing between a selected local ray and a selected exceptional
surface, checked with the half-step \(\zeta_{16}\) root phase,
\((2\pi i)^2\) Tate factor, and a double-locus boundary. A single ray
in the kernel of the local-to-global map, or one incompatible pairing,
would falsify a proposed identification while leaving the source
theorems intact. Until then the outcome is **structural source contact
plus exact no-shortcut obstructions**, not a rational comparison or a
new Hodge cycle producer. `automatic_promotions=0`.
