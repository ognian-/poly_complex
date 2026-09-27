# Theory289 post-blind exact-source and orthogonal packet

This fresh source pass followed the frozen Theory289 blind packet. The mirror
was read-only; no downloads, corpus edits or source-management actions occurred.
There are two inspected primary source mechanisms, not two independent
validation samples for the authored extension checker.

## Source A: finite regular-projective detection

Markarian, pinned arXiv2609.21356v1; mirror directory uses the unsuffixed ID.
Archive SHA256 `2345b7fd94a4cd622874904faac442695762b7bb17410245a6de9d8202e37041`.
TeX `../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex`, SHA256
`de1beb8da27ab73388ebb2d2e23037dd6b463320841c321339bfe0cd8d6120db`.
Inspected lines166–225 and570–635, especially the regular-projective paragraph
in the proof of `thm:general-defect-transport`.

The algebraic mechanism evaluates natural operations on the representing
regular projective of a weighted path algebra, then uses compatible finite
quotients for its degree completion. Source inputs have vertices E,Phi,
N0,c,v with N1=-vc; N0,v have degree1 and c degree0, and sufficiently large
weighted paths act by zero. The source's analytic comparison is for finite
complex gluing data; its Hodge conclusion additionally retains rational
Betti data, mixed-Hodge filtrations, constant Tate graded pieces and
admissibility at0,1,infinity. This packet imports none of those analytic or
Hodge conclusions into a finite rational table.

Portable ingredient: evaluation on a genuine regular module separates
algebra elements. Authored extension: exact normalized bimodule cocycles and
their splitting equation, proved independently in `theory289-search-proof.md`.
The source does not supply the authored cocycle, noncentral module, algebra
section, or native H adapter.

## Source B: commuting matrices plus a cyclic vector

Šivic, *2-step ideals and commuting matrices*, arXiv2609.24491v1.
Archive SHA256 `9145bd5ab6d42150d245309cacff1bee9bfbec62117f04f93de56b27396981da`.
TeX `../poly-assist/sources/arxiv/2609.24491v1/source/arxiv-2-step_ideals-commuting_matrices.tex`,
SHA256 `76c4d5d0275cd6fde0e9aff91694b7d3987114ddcd9b422d4947a377875501a7`.
Inspected lines80–210, selecting §2.2's finite module-to-algebra mechanism,
not the whole paper's dimension estimates or Hilbert-scheme assertions.

The source works over an algebraically closed field and considers commuting
matrices A1,...,An with a cyclic vector v. Evaluation p↦p(A)v is surjective;
its kernel I is an ideal, and the quotient polynomial algebra gives both the
module and the generated commutative algebra. The elementary evaluation
argument itself is independently valid over Q; no geometric base-field
transport for the paper's moduli statements is claimed here.

Cheapest positive pilot: the regular action of t on Q[t]/t³, with cyclic
unit1 and orbit basis(1,t,t²). This is explicitly tested in the same finite
cubic receiver as the nonsplit cocycle. It confirms a source-to-local
mechanism match, not the paper's Hilbert-scheme theorem.

Orthogonal hostile: replacing commuting matrices by an arbitrary cyclic
noncommuting representation breaks the algebra conclusion. Take

    X=E12, Y=E21 on Q², v=e1.

Then v,Yv span Q², but Xv=0 and XYv=v. The annihilator of v is therefore a
left ideal which is not a right ideal. The generated image algebra is M2(Q)
(dimension4), while the cyclic module has dimension2. Thus “cyclic module”
cannot silently replace “regular module” in the noncommutative receiver.
This is an independently reconstructed exact counterexample, with a separate
test, not a negative statement about Šivic's guarded commuting construction.

## Reviewed mechanism contract and reopening

Stable mechanism ID: `finite-cocycle-extension-regular-section`.
Checked-instance input: finite rational A,M,f tables with declared basis,
unit, both actions, normalized cocycle, exact element, observer and variance.
Move: certify B=A⊕_f M, compute its faithful regular action, solve delta(h)=-f,
and compare the middle module with its two actual constituents.

Preserved: multiplication, both actions, source-bound table digest, unit,
coefficients, order, square-zero ideal, quotient, section equation and full
linear obstruction. Newly observable: noncentrality, algebra-section
obstruction, and constituent-hidden middle action. Forgotten/not supplied:
geometric realization, Hodge/Betti data, native H coefficients, completed
limits and any unspecified representation map.

Positive source ingredient: regular-projective evaluation. Hostile source
adaptation: cyclic but noncommuting is not regular. Target probes: all basis
associators, mixed action identities, cocycle differential, unit evaluation
and primal/dual splitting certificates. Entry authority: reconstructed finite
algebra plus computational instances, subject to main adjudication.

Research-recipe successor: find a named native quotient or representation
whose images produce these finite tables and preserve the target cocycle or
commutator. Unknown native producer is retained as debt, never an executable
construction. A mere square-zero analogy has no such authority.

Historical reopening is triggered by the old central-dual receiver's exact
boundary: it cannot represent unequal left/right M-actions or nonzero f.
The old service is not modified. The new explicit table family reopens these
specific questions, with its own finite guard proof and unchanged legacy
central input verified on the common two-dimensional case.

No global search-speed, source-binding, Hodge, solid or perfectoid conclusion.
`automatic_promotions = 0`.
