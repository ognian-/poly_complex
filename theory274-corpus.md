# Theory274 — labeled probe maps recover rational skyscraper support

Post-blind exact-source and orthogonal-reopening packet. Baseline
`edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc`; advisory;
`automatic_promotions=0`. No mirror write, download or atlas mutation.

## Source, substantive reading and authority

The actually mirrored source is Beren Sanders, *The Serre-Grothendieck
Finiteness Theorem for the cohomology of coherent sheaves*,
`2609.28945v1`. TeX SHA256:
`2d7f797ff5e0a6f931ccd3be3216b07cb8c90662c1c23396a8b2f4782b1dedb8`;
archive SHA256:
`74b81a40f655bf4c9d824d875a1ad63975b3c134b48e5e272f567d1f82ae96ad`.

Read source lines 499–637 (main hypotheses, derived conventions and
generators), 823–955 (proper pullback, proper-twist detection, the full
projective diagonal proof and perfect-twist reduction), and 971–1030
(main and bounded-coherent theorem statements/proofs and ending).
The source's earlier virtual-smallness proof was not newly reconstructed
in this lane. The general theorem remains source-scoped; the new
receiver-local point-separation argument below is our deduction, not
credited to the paper. This deepens an already used source rather than
counting it as a new paper discovery.

The theorem's global hypotheses are a finite-type separated morphism of
noetherian schemes; all source schemes are quasi-compact and
quasi-separated. Properness is equivalent to preservation of
pseudo-coherence and to detection after all perfect twists.
Pseudo-coherence is bounded-above coherent cohomology here; it is not
perfection or bounded amplitude. The bounded-coherent theorem is
separate. Proper pushforward alone is not conservative or a finiteness
detector: the paper's P1 O(-1) example is an explicit hostile.

The selected mechanism is more concrete. On pi:P^n_Y->Y the actual
diagonal resolution has terms

    p^*O(-i) tensor q^*Omega^i(i),  0<=i<=n.

Tensor it with p^*A and apply Rq_*. Projection formula and flat base change
give

    A in thick{Omega^i(i) tensor Lpi^* Rpi_*(A(-i))}.

The source uses a resolution with maps, not an unordered list of its
terms. Zero/finiteness detection follows by thick closure. Reconstruction
requires the maps and extension data of that resolution. The source
does not provide a solid-category realization, a native Hodge cycle
map, or a categorical Kähler arrow.

The inherited three local source slips remain typed guards: the last
term at source line 929 must omit the extra f_* on a Y-object; line 946
must target Dps(Y); line 1008 uses bounded-coherent, not merely
pseudo-coherent, to infer the required left bound. These were already
recorded in Theory273 and are not new discoveries.

## Native reopening: coordinate maps separate rational skyscrapers

This implements the independently frozen question
`T274-BQ-ORTHOGONAL`. Fix a field k and the *same labeled* P^2_k.
For a k-rational point p let K_p=k(p), and write

    L_i(p)=H^0(P^2,K_p(-i)), i=0,1,2.

All three are one-dimensional and their derived cohomology has no
other degrees. Thus the tuple of vector-space isomorphism classes is
the same for every p, as in the inherited hostile.

Retain the actual maps induced by multiplication by each labeled
homogeneous coordinate:

    m_(j,1)(p): L_1(p) -> L_0(p), j=0,1,2,
    m_(j,2)(p): L_2(p) -> L_1(p), j=0,1,2.

For p=[a0:a1:a2], choose its representative a as a basis of the
tautological fibre O(-1)_p, and a tensor a for O(-2)_p. Use 1 for
L_0(p). Both rows of three maps then have scalar entries (a0,a1,a2).
This is an evaluation of actual sheaf morphisms, not an arbitrary
matrix with matching dimensions.

**Proposition.** The labeled three-arrow diagram
(L_1(p),L_0(p),m_(0,1),m_(1,1),m_(2,1)), up to simultaneous
isomorphism of its two one-dimensional vertex spaces, determines p.

**Proof.** Suppose the diagrams for p=[a] and q=[b] are isomorphic, with
nonzero scalars lambda_1 at L_1 and lambda_0 at L_0. Commutation gives

    lambda_0 a_j = b_j lambda_1, for every j.

Hence b=(lambda_0/lambda_1)a, so p=q in P^2(k).
Conversely proportional nonzero triples yield such scalars and hence an
isomorphism. At least one a_j is nonzero, so no zero tuple is admitted.
This proves the assertion over every field. The second arrow row is
redundant for this restricted class of objects.

Therefore map data reopens the inherited value-only negative in a
precise receiver: rational skyscrapers. It does not negate that negative
or retrospectively change its input contract.

## Cheap controls and exact finite receipt

The independent F3 enumeration normalizes a nonzero triple by scaling
its first nonzero entry to 1. It enumerates the 13 rational points and
groups them by the retained arrow data up to the vertex basis action:

| Data retained | Isomorphism classes on P2(F3) |
| --- | ---: |
| Three one-dimensional probe values only | 1 |
| Full labeled coordinate-arrow triple | 13 |
| Only x0,x1 arrows; x2 omitted | 5 |
| Only zero/nonzero pattern of arrows | 7 |

Omitting x2 merges [1:0:0] and [1:0:1]. Retaining only which arrows are
nonzero merges [1:1:1] and [1:2:1] over F3. Forgetting coordinate labels
would permit permutations of support coordinates and is not comparison
on the same fixed projective receiver.

The algorithm is explicitly: loop over F3^3 minus zero, retain triples
whose first nonzero coordinate is 1; canonicalize retained arrow vectors
by common nonzero scaling; count signatures. The checks assert the four
counts 13,1,5,7 and the two displayed collisions. This is finite
bookkeeping, not proof of arbitrary-field point separation or of
general derived reconstruction; the preceding direct argument proves
the former.

## Typed interface, falsifiers and missing adapters

Candidate input: a field, labeled P2, a rational-skyscraper guard, two
one-dimensional probe spaces and three actual multiplication maps.
Candidate output: the recovered projective point, or a mismatch if the
three maps vanish or cannot share the stated source/target.
The checker compares arrow triples up to one common nonzero scalar;
three unrelated rescalings would erase the ratios and are forbidden.

A general coherent sheaf or derived object is not covered by this
restricted decoder. Such an extension needs an actual enhanced module,
diagonal differential/extension data, and proof of equivalence in the
chosen receiver. Finite generation of observed groups alone supplies
none of those maps. Nonrational closed points need their residue fields
and linear actions; the one-dimensional k-space guard fails.

No direct standing-client adapter is supplied. The source's ordinary
scheme-derived diagonal is not a solid completed-tensor or perfectoid
descent comparison. It does not produce algebraic cycles/filtered periods,
native Kähler moment arrows, or lattice/building maps. All 15 hard
gates remain open.

Discovery origin is the blind prospective map-data question, followed by
a fresh selected-proof read and the explicit local coordinate argument.
Source-scoped theorem, receiver-local proposition and finite computational
receipt remain separate authority classes. Main-agent adjudication owns
any atlas or grammar admission.

