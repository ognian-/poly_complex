# Source helper: twisted bicategorical shadows (2609.04660v1)

Root completed structural traversal of `source/main.tex`, lines 1–5691, and
`source/shadows.tex`, lines 1–15. The two files under `src/` have identical
pinned bytes and were checked as duplicate copies, not independently read.
The PDF is redundant to these TeX sources; no separate PDF traversal or visual
diagram inspection is claimed. TikZ diagrams were read in their source form.

Main source SHA-256:
`e21115e2fb4e655d925f9b4cfd2e9e9de8610bbe3a973ce1f5cac80c7efc9c64`.
Macro source SHA-256:
`8c9e6d34101ae7f4580568d4055c1ddf425b9dae75a57df54e362be6c07ce986`.
Paths are relative to the repository:
`../poly-assist/sources/arxiv/2609.04660v1/source/main.tex` and
`../poly-assist/sources/arxiv/2609.04660v1/source/shadows.tex`.

## Structural map

- Introduction, 152–392: ordinary shadow coherence fails for twisted THH;
  the proposed receiver retains group-indexed twisting, conjugation and
  centralizer action. The Dennis comparison is degree-zero and restricted
  to representatives with the requisite chosen twist structure.
- Background, 393–1155: Burnside spans, Mackey/Green modules, relative box
  product, finite free/projective modules, shadows, dual pairs, ordinary
  Hattori–Stallings trace, cyclic bars and twisted THH.
- Bicategories of twists, 1156–2090: strong monoidal
  `Theta_A: G -> Pic_B(A)`, invertible twist cells, coherent intertwining
  constraints and compatible 2-cells. Transport across composites retains
  order and source/target. Bimodule twists identify with semilinear actions.
  Naive G-spectra and genuine cyclic-equivariant spectra are distinguished.
- Twisted shadows, 2091–2929: transport-decorated cyclicity, twisted hexagon
  and triangle, conjugation transport, centralizer actions and 2n-periodicity;
  duals lift by inverse mates. G-Morita equivalence preserves twisted unit
  shadows. THH/HH examples use the imported ordinary Hochschild shadow and
  model-categorical hypotheses, not arbitrary realizations.
- Twisted trace, 2930–3981: coevaluation, equivariant map, twisted cyclicity,
  evaluation; tensor–Hom factorization into the twisted Hochschild quotient.
  Algebraic and internal Mackey variants retain balanced relations. The
  generalized Dennis comparison requires perfect modules and a prescribed
  homotopy-class factorization through the chosen twist.
- Orbitwise Dennis, 3982–4836: restriction/induction/conjugation preserve
  finite free modules and retracts and intertwine the twist. K0 Mackey laws
  arise from compatible natural isomorphisms. Induction is only oplax
  monoidal: its trace compatibility is proved separately on representables,
  then extended to retracts by twisted cyclicity.
- Reduced trace, 4837–5066: arbitrary maps into the twist need not be
  invertible. Quotienting by zero endomorphisms produces reduced K0;
  the m=1 Tambara-norm Teichmüller instance is recovered. This is not a
  reconstruction of all Witt operations.
- Properties, 5067–5447: tightening, sliding by mate substitution, additivity
  under additive/biproduct hypotheses, reverse-order composition of traces.
- Appendix, 5448–5691: finite-set representables are self-dual; evaluation
  represents Hom from finite free modules. Exactness plus filtered-colimit
  preservation gives finite projectivity. Tensor–Hom comparison passes from
  representables to retracts and identifies dualizable Green bimodules.

## Candidate mechanisms and decisive guards

1. **Twisted cyclic closure retains monodromy.** Proof at 2166–2218 expands
   cyclicity into ordinary rotation, twist swap and transport. Proof at
   2398–2445 combines two rotations into `C_{g,g}` and uses the centralizer
   action to deduce its nth power is identity when g has order n. Retain g,
   Theta, tau, and their coherence. Ordinary twofold return is not asserted.
   Proposed cheap control: R=Q with trivial C2 ring action, one-dimensional
   sign representation M and trivial N. The twofold operator is -1 and the
   fourfold operator is 1. This control is a proposed local reconstruction,
   not a numeric experiment performed by the paper.
2. **Equivariant Morita transport requires the chosen structure.** Proof at
   2549–2578 lifts duals by inverse mates; proof at 2712–2721 compares twisted
   unit shadows using inverse evaluation, twisted rotation, inverse
   coevaluation. An underlying ordinary Morita equivalence is recognized
   only after a G-twisted 1-cell is supplied. It does not create equivariance
   from an arbitrary undecorated equivalence.
3. **Trace compatibility through an oplax functor is not automatic.**
   4552–4600 proves induction compatibility on a finite-set representable
   by an actual induced-span calculation. 4683–4746 extends it to a finite
   projective retract using `tilde_gamma = {}^g i gamma p`, twisted
   cyclicity and the induced splitting. The extended map on the finite free
   module need not be invertible. The missing input for a new receiver is
   its explicit free-case comparison, projection formula, twist
   identification and retract data; a bare functor keyword is insufficient.
4. **Balanced twisted trace descends to a quotient.** 3023–3092 gives the
   balancing identity `[xi(p)r]=[g(r)xi(p)]`. 3170–3200 proves twisted sliding
   by naturality of tensor–Hom and equality on pure tensors. 3518–3555 gives
   the internal version after an epimorphic relative-box quotient. Dropping
   the twist in the defining coequalizer changes the receiver.
5. **Reduced endomorphism trace admits noninvertible inputs.** 4924–4990
   preserves the exact category of maps into a twist, then takes the
   cokernel of the zero-endomorphism inclusion because its trace vanishes.
   5032–5057 evaluates the rank-one norm map to its class. This supplies a
   prospective completion pattern, not a native atlas constructor.

## Limits and transfer questions

Structural traversal is not independent proof verification. Ponto–Shulman,
AGHKK, model-category assumptions, Mackey projection formulas and Tambara
comparison results are imported dependencies not read in this helper pass.
In particular, direct-sum trace additivity alone should not be substituted
for exact-sequence additivity; the latter requires its categorical argument
or imported Dennis-trace theorem.

A single semilinear automorphism is not automatically a coherent finite
group action. For trivial C2 action on Q, multiplication by 2 is invertible
but does not square to identity; it cannot supply the claimed C2 structure.
Similarly, a noninvertible Frobenius endomorphism is not a Picard twist by
analogy alone. Genuine/naive equivariance and chosen left-to-right
composition convention remain part of each proposed adapter.

Possible atlas uses: typed circulation/trace closure, fold residuals retaining
holonomy, object-per-dimension duality/coherence, and finite-free/retract
comparison receivers. Each still needs receiver-local instantiation. No
Hodge, condensed/perfectoid, subfactor or native-filler obligation is
discharged here; no atlas/grammar binding or promotion is authorized.
