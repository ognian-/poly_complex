# Theory273 — independent review of the invisible native completion defect

Advisory mathematical review of `theory273-solid.md`, SHA256
`24135f12ba4dffe61089157e8579453798116c9c50274f5d0aa6b1cd2b12bafc`.
The reviewer is independent of the construction author. Baseline
`9818c18f346d2bcf818899c29c0610f5afb654ae`; automatic promotions remain zero.

## Verdict and exact authority

No blocking mathematical error was found in the constructed nonzero
Gamma-invisible object inside the E-local, t-invertible native category.
The proof genuinely strengthens the inherited example, which was annihilated
by E-localization. It constructs an actual counit cofiber and a nonzero map
from a native compact probe, not merely equal section groups or an analogy.

The entire new proof, the complete source file
`2403.08472v3/source/general_solid.tex`, Theory266 Sections 1–3,
Theory271's complete all-object exchange proof, the Theory272 native defect
argument and its independent invisible-example review were read as necessary
inputs. Source SHA256 remains
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The imported infinite results were not replayed as a trust ritual. This is
mathematical reconstruction, not native solid-category execution or a Lean
proof. No author proof, mirror, atlas or grammar file was edited.

## 1. The cellular lemma survives the non-generator hostile

The important distinction is compact object versus compact generator.
For a compact object G with ordinary derived endomorphism algebra C,
the enriched tensor-Hom adjunction F⊣gamma exists in the stated presentable
stable algebraic category. Use its actual derived copower/bar construction,
not a discrete embedding of section modules.

Compactness of G makes gamma preserve filtered colimits. Exactness makes it
preserve finite coproducts; arbitrary coproducts are filtered colimits of
finite ones. Thus gamma preserves coproducts and all stable colimits.
The unit id→gamma F is an equivalence at C. Both sides preserve colimits,
and its equivalence locus is stable, so generation of D(C) by C proves
the unit equivalence everywhere. This requires no claim that G generates V.

The image of F is Loc(G) and is retract closed, by full faithfulness and
idempotent completeness of D(C). Applying gamma to the actual counit triangle
makes its first arrow an equivalence, so QX is in ker gamma. For Z in
ker gamma, mapping F gamma X into Z gives zero. Mapping the triangle into
Z therefore gives the required reflector, in all degrees.

For a compact generator P_alpha of V, Map_K(QP_alpha,-) is
Map_V(P_alpha,-) restricted to K. The inclusion of K preserves filtered
colimits because gamma does, so QP_alpha is compact in K. Their mapping
spectra jointly detect zero because the original family does. This
establishes generation in K, not compactness of these images back in V.

There are two separate nonvanishing conclusions. If QP=0 for compact P,
then P=F gamma P, forcing gamma P compact by full faithfulness and
colimit preservation of F. If only the quotient map q_P were zero in pi_0,
exactness would split the counit onto P; retract closure places P in the
same image and gives the same contradiction. Thus q_P is itself a certified
nonzero detecting map, not only an unspecified map forced by generation.

## 2. The actual solid localization and endomorphism ring

For R=E[1/t], the idempotent localization R tensor - has local objects
exactly N={E-local and t-invertible objects}. Its right-adjoint inclusion
preserves colimits because tensor with R commutes with colimits, and
preserves limits by the local mapping-space condition. These facts do not
assert that R tensor - preserves products.

The source's compact native products P_J=product_J B remain distinct
from discrete images of ordinary product modules. For
G_J=R tensor P_J, localization adjunction and the inclusion's filtered-colimit
preservation prove compactness in N. Generation follows by the same
adjunction. In particular R is compact in N even though no compactness in
the original solid category is needed.

The equality

    RHom_N(R,X)=RHom_S(B,X)=Gamma X

is the actual localization adjunction. Applying it to R and using B's
compactness identifies the entire derived endomorphism object as
C=Z[[t]][1/t] concentrated in degree zero. Multiplication agrees with
the ordinary section ring because R is the unit of the localized monoidal
category. The C-module-valued gamma therefore refines the original Gamma;
forgetting the C-action is conservative for vanishing. No nonzero degree
of derived Gamma is hidden by the notation.

## 3. Infinite rank and the order of product/localization

The inherited E-product exchange gives E tensor P_J=product_J E.
Gamma preserves that product. B's compactness then allows Gamma through
the actual filtered multiplication-by-t localization. The order yields

    Gamma_C(G_J) = (Z[[t]]^J)[1/t],

not product_J Z[[t]][1/t]. Coordinate projections are actual R-linear
maps G_J→R, so this is a C-linear identification, not only an abstract
isomorphism of groups.

A section has one common lower bound for all Laurent degrees. The vector
(t^(-j)) in product_N C violates every common bound while satisfying one
on each finite coordinate subset. This diagnoses exactly the prohibited
interchange, without using that interchange anywhere in the construction.

The standard e_j vectors remain independent after passing to the fraction
field of the domain C: each coordinate projection survives localization
and extracts its coefficient. Thus their C-module has infinite rank and
cannot be finitely generated. Merely finding arbitrarily large linearly
independent subsets in an unspecified non-domain module would not suffice;
the proof explicitly uses the domain and its fraction field.

The auxiliary compactness test is sound even without a noetherian shortcut.
A degree-zero compact ordinary module is the filtered colimit of its
finitely generated submodules. Factor its identity through one member and
take H^0; it becomes a quotient of that finite member. Therefore it is
finitely generated. This proves the noncompactness needed in the cellular
lemma by an all-index argument, not a finite rank sample.

## 4. The actual hidden object and completion comparison

Take J=N and the counit cofiber H_J=QG_J. All its terms and maps lie in N.
The lemma and the noncompact section module prove simultaneously

    H_J != 0, Gamma H_J = 0, and q_J:G_J→H_J is nonzero.

The zero Gamma is in every degree. It is not a series-growth witness
with nonzero ordinary sections. Since t is invertible on H_J, every
derived t-power cofiber vanishes; hence Lambda H_J=0. E-locality gives
L H_J=H_J. Therefore the actual comparison is H_J→0 with nonzero
cofiber H_J[1], while its entire derived section comparison is 0→0.
This directly defeats the proposed criterion even after E-locality has
been supplied.

For finite J the same construction vanishes because G_J is a finite
sum of R and lies in the cellular image. The guard is infinite J, not
a large enough finite test. The old Theory272 H with LH=0 is neither
used as the new object nor retrospectively reclassified.

As a separate reviewer deduction, H_J is in fact **not compact in N** for
infinite J, although it is compact in K. If it were compact in N, the
triangle F Gamma_C G_J→G_J→H_J would make its first term compact.
Full faithfulness and colimit preservation of F would then force
Gamma_C G_J compact in D(C), contradicting the preceding argument.
This is compatible with the submitted proof's deliberate refusal to
promote compactness from K to N; it is not required for the main theorem.

## 5. The refined complete test and positive guarded class

For V_M=D(M)[-1], the triangle
F Gamma_C V_M→V_M→QV_M separates the section-visible cellular part from
the section-invisible part. The supplied H_J compactly generate K, so

    Gamma_C V_M=0 and all Map_K(H_J,QV_M)=0

is equivalent to V_M=0 and hence to the native comparison being an
equivalence. Both conditions are necessary; H_J disproves omission of
the second. Mapping spectra in all degrees are essential. Representability
identifies the first test with the derived Roos limit on Gamma LM, retaining
lim and higher inverse-limit contributions.

If a construction certificate places V_M in Loc_N(R), then QV_M=0 and
Gamma is conservative there by full faithfulness. This is a genuine
positive guarded rule. Membership in N, unit support, finite reductions
or section completeness alone do not provide that cellular certificate.

The construction remains non-finitary: neither an effective finite
description of F((A^N)[1/t]) nor a finite decision procedure for all H_J
probes is claimed. The inherited universe-bounded generator family is
retained, and one countable H_J is not said to generate every invisible
object.

## 6. Remaining boundaries

No solid/perfectoid adapter, descent theorem, ComparisonNerve realization,
Tor-amplitude or dualizability claim follows. The all-small-product and
countable-tower exchange for E is unchanged; R localization has its own
different product behavior. The construction is receiver-local and
mathematically proved subject to the pinned solid foundations, while
formal verification and native-category execution are explicitly absent.
Only main-agent adjudication can publish authority changes.
