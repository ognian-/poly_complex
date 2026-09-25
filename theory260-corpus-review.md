# Theory260 — bounded corpus and orthogonal review

Advisory review after the frozen blind halo; `automatic_promotions = 0`.
Actual source-byte pins and locators are in `theory260-corpus-review.json`.
The two mirrored papers were read in place, without corpus downloads or edits.
The user-requested unmirrored HTML was inspected directly. No source theorem
below is claimed to be executed by the atlas.

## Primary source and authority boundary

[Leoncini, 2609.28435v1](https://arxiv.org/html/2609.28435v1), §3.0.1,
Theorem 3.15 and §4.2, assumes symmetric monoidal model structure, cofibrant
unit, projective enriched functor model structures, and locally
fibrant-cofibrant categories. Weak functors require derived representability;
arbitrary profunctors need not qualify. Theorem 4.16 additionally requires
terminal unit and contractible specified realizations. Finality changes with
the enriching model structure. These hypotheses do not construct a native
functor or identify finality, representability and equivalence.

Our finite Set-valued tables are an independently checked specialization, not
an implementation of enriched replacements or localization. In chain
complexes the tensor unit R is not terminal; the terminal-unit theorem cannot
simply be transferred there. Theory147 already supplied a derived-bimodule
equipment interface. Theory260 adds finite native data and checks, not the
first equipment ontology.

## Finite cuts: a concrete multi-representable successor

The recognition theorem in mirrored `2609.10110v1` requires finite
`P=A ⊔ B`, ideal/filter partition, disjoint upper **and** lower cones for
distinct minima `M(a)` above each `a`, and compatibility along `a≤a'`.
These force unique coherent bijections `M(a)→M(a')`. The negative order uses
`b≤m` for some `m∈M(a)`; reversibility retains the partition. Its universal
derived-equivalence conclusion invokes Ladkani's theorem for abelian diagram
coefficients. This remains source-scoped beyond the native A2 pilot.

Here is an independently reconstructed interface inference, not an atlas
promotion. For fixed `a`, define the covariant B-functor

    I_a(b) = {*} if a≤b, else empty.
    I_a ≅ coproduct over m∈M(a) of Hom_B(m,-).

Finiteness supplies a minimal predecessor; upper-cone separation makes that
predecessor unique. Hence the displayed pointwise bijections commute with
every B-arrow. The negative mixed row is similarly the coproduct of
`Hom_B(-,m)`, now using lower-cone separation. The construction switches
variance: positive mixed incidence is `A^op × B`, whereas the negative row
is `A × B^op`, the convention used by the current equipment. It is not an
untyped replacement of one matrix by its transpose.

The smallest decisive test is `a→b₀` and `a→b₁` with incomparable `b₀,b₁`.
The cut is admissible. Its positive row is singleton-valued at both B-objects,
but neither `Hom_B(b₀,-)` nor `Hom_B(b₁,-)` has that value profile. Thus the row
is a disjoint sum of two representables, not one representable. A constructor
limited to single representing objects would reject a valid admissible cut.
The successor is a typed finite family of representing objects, retaining
the forced compatibility bijections and both variance conventions.

The source's five-object counterexample also matters: ideal/filter and
separation without compatibility can make the proposed negative relation
nontransitive. No Boolean incidence fold repairs that missing hypothesis.

## Oplax comparison: reflection, not blanket repair

In mirrored `2608.06551v1`, `MainThmDual` assumes small filtered I and a diagram
`C:I^op→Cat(I)`; every fibre has I-shaped colimits and every transition
preserves them. The ordinary limit is reflective in the oplax limit, with
stage i obtained by a colimit over `I_{i/}`. The counit is invertible on
cartesian sections; a general oplax section's unit need not be invertible.
`AdjunctionDual` further needs an actual natural transformation of pointwise
right adjoints, and retains levelwise Beck–Chevalley for its transformation
comparison conclusion.

Its `TobiasExample` supplies an orthogonal hostile: the V-shaped poset with
an initial object and two incomparable arms is contractible, but has no
terminal object. Its map to a point is coinitial but has no right adjoint.
This separates contractibility-based comparison from representability and
adjoint existence. The statement concerns the fibre transport V→*, not a
claim that the total `min:[1]×[1]→[1]` has no adjoint.

Native gaps remain: no infinity-categorical oplax-section executor, automatic
filtered-colimit preservation proof, or general admissible-cut chain functor
is supplied. A finite graph SDR and its explicit compatibility squares are
independent sufficient data, not consequences of naming this reflector.
All four standing benchmark clients retain their native realization debts;
this literature packet alone discharges none.
