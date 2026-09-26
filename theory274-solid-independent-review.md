# Theory274 — independent review of finite-cell detection and product invisibility

Advisory mathematical review after the Theory274 blind freeze. Baseline
`edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc`;
`automatic_promotions=0`. Reviewed `theory274-solid.md` at SHA256
`b17061cfa42cdd085b5eda3559725f2dda2a493443165ed78a1078ca2ec31f3b`.
No author proof, mirror, atlas or grammar file was changed.

## Verdict and dependency boundary

No blocking mathematical error was found in the three main theorems.
They are receiver-local statements in the inherited N and its actual
cellular adjunction, not merely statements about ordinary sections.
The finite-cell factorization, ordinary finite-free filtered presentation
and nonzero product-quotient map are supported, with the stated compactness,
noetherianity, common-pole and native-map guards.

Necessary dependencies were inspected, not bulk-replayed: the full
Theory273 cellular/invisible construction already read in the blind
lane, its independent review, the complete Theory271 all-object exchange
proof, and Theory266 Sections 1–3 for the original compact completion.
The relevant finite-matrix implementation was read for its authority
boundary. The primary solid source remains inherited and hash-pinned;
it was not newly reread or widened in this review.

The current proof includes **every shift** of the compact generators
in the positive presentation criterion. This is the correct all-degree
version. No corrective proof edit is requested.

## 1. Q-null maps and finite R-cells

Under Q left adjoint to the inclusion of K, the map Qf corresponds to

    q_X composed with f : P -> QX.

Taking pi_0 of the exact mapping triangle from
F Gamma_C X -> X -> QX says that this class is zero exactly when f
lifts through the *actual counit*. The theorem is existential in the
chosen lift/nullhomotopy, not a canonical finite-factorization algorithm.

D(C)=Ind(Perf(C)) supplies a filtered perfect presentation of Gamma_C X.
The author's semi-free explanation is adequate: cells can be introduced
in natural-number construction stages; each differential uses finitely
many earlier cells. A finite set has a finite differential-closed
dependency closure, yielding a finite free complex. Finite unions give
the filtered system. Exactness of ordinary filtered colimits realizes
the semi-free complex as its derived colimit.

Since F preserves these colimits and P is compact in N, the lifted map
factors through one F(V_a). Its composite with the counit is the
required native factorization. Conversely Q kills F(V_a), so the
factorization makes Qf zero. Shifting P proves the statement in every
degree. Applying it to id_P gives the compact-cellular classification:
P is a retract of F(V_a), hence lies in thick(R).

The positive compact-presentation extension is also sound. Q preserves
the specified colimit. Any map from a shifted compact generator H_J
to QX factors through one QP_a; its subsequent structure map is zero.
All mapping groups from the generating shifts vanish, so QX=0.
This uses actual structure maps P_a->X, not inverse-system projections
or unrelated finite coordinate restrictions.

The infinite-rank section obstruction follows by applying Gamma_C to
a proposed factorization. After flat localization to K=Frac(C), a
perfect C-complex has finite-dimensional cohomology in every fixed
degree. An infinite-rank image cannot pass through it. No conservativity
of Gamma on all N is used.

**Additional native hostile, independently reconstructed:** for infinite J
take f=q_J:G_J->H_J. Its source is compact in N and Gamma_C(f)=0.
But Q(f):H_J->QH_J identifies with id_H_J, since H_J is already Q-local.
It is nonzero. Thus even *zero* section rank does not imply Q-nullness
or finite-cell factorization. This makes the stated non-converse exact.

## 2. The finite-free relation-lifting category

The matrix orientation is correct. For parallel maps v->w,
D=D1-D2 is m-by-n and wD=0. Choose one pole bound for the finite
tuple w and one for the finite relation matrix D:

    w=t^-d a, D'=t^e D over A, a(j) D'=0 for every j.

The last equality holds in A, not merely after localization, because
A is a domain and A^J injects into C^J. The module of row solutions
U=ker(A^m -> A^n), with right multiplication by D', is finitely
generated over noetherian A=Z[[t]]. Pick finitely many row generators
k_l and, for each j, coefficients b_l(j) in A. These form b_l in A^J:
their coefficients need not have a size bound, only nonnegative
t-degrees. Hence z_l=t^-d b_l still share the single pole bound d.

The resulting r-by-m matrix T has

    w=zT and TD'=0, hence TD=0.

It is exactly an arrow w->z coequalizing D1,D2. Concatenation and the
empty tuple supply the other filteredness axioms. Set-indexed choices
are allowed, but do not become continuous or computable choices.

Surjectivity of colim C^n -> M_J uses one-entry tuples. If x is in its
kernel, x and zero are parallel arrows from the one-entry zero tuple
to v; filtered coequalization kills x later. Thus the colimit is M_J.
Because ordinary filtered colimits are exact, it is also the derived
colimit, and M_J is flat over C. This is an ordinary-module result only.

An alternate consistency check is the familiar coherent-ring product
principle: A is noetherian, so A^J is ordinary flat and remains flat
after localization. The explicit row-kernel argument above is stronger
for this task because it retains the supplied matrices and common pole.
This alternate observation is not used as a substitute for that derivation.

## 3. Native counit and cofiber presentation

Each finite tuple v:C^n->Gamma_C G_J gives the native map
F(C^n)->F Gamma_C G_J->G_J. This construction, rather than arbitrary
maps with the same sections, supplies all transition coherences.
Applying F and taking colimits therefore reconstructs the actual counit.

The filtered indexing category is nonempty and contractible; its
constant G_J diagram has colimit G_J. Exactness of colimits now gives

    colim_v cofib(R^n(v)->G_J) = cofib(F(M_J)->G_J) = H_J.

Each stage is compact in N, being a cofiber of compact objects.
Its section complex has H^-1=ker(v), H^0=M_J/im(v) and no other
cohomology. For infinite J the latter has infinite fraction-field
rank: quotienting by an n-generated image cannot remove infinitely
many independent coordinate vectors. It is therefore nonzero.

At the colimit, the section map becomes id_M_J and the full derived
section complex vanishes. This is compatible with the nonzero native
H_J because Gamma is not conservative.

A useful further cross-check is that Q sends **every** stage cofiber
to H_J, naturally: Q(R^n)=0 and Q(G_J)=H_J. It sends each transition
to id_H_J under these equivalences. The invisible piece is already
constant throughout the compact approximation, even while its section
complexes disappear at the filtered colimit. No finite coordinate
sampling is being used to prove this native fact.

## 4. Product noncellularity and the actual detecting map

N is closed under products in S, and representability of Gamma_C
computes the sections of X_J=product_J^N R as C^J in degree zero.
The actual coordinate projections yield

    Gamma_C(rho_J): (A^J)[1/t] -> C^J,

with its literal uniform-pole inclusion. The standard e_j are in this
image. Their coordinate projections remain independent after tensoring
with K, so the image has infinite rank for infinite J.

Apply the already checked compact-source obstruction to
rho_J:G_J->X_J. It proves the *map* Qrho_J is nonzero, not just that
an unspecified map detects QX_J. Therefore QX_J is nonzero and X_J
cannot be R-cellular. Finite J gives a finite biproduct of R and is
cellular. This verifies the sharp finite/infinite distinction.

The inverse limit of the specified dropping-coordinate tower R^n is
the native countable product: mapping out of any object reduces this
to the inverse limit of finite products of mapping spectra. Split
bonding maps do not make that product cellular. Q sends each finite
stage to zero but its limit to a nonzero object, so Q does not preserve
this limit. E tensor -, R tensor - and Q remain distinct functors;
the inherited all-product E-exchange is not contradicted or reopened.

For the finite-deletion assertion, split the native product of B
according to J=S disjoint union (J-S), use a finite biproduct and then
apply R tensor -. If S is finite its summand is R^S, killed by Q.
The resulting H_J=H_(J-S) is induced by actual coordinate maps. An
infinite two-part split retains both H-summands; arbitrary deletion
of an infinite part is not licensed.

## 5. Independent exact control and falsifiers

A separate sparse integral Laurent calculation, without importing the
campaign checker, used

    T=[[-t,2,0],[0,0,1]],
    D=[2 t^-3, t^-2, 0]^transpose,
    w=zT, common pole bound d=5.

It checked TD=0 and wD=0 on seven supplied coordinate rows, with
z_1(j)=t^-5+(j+1)t^j and z_2(j)=2t^-5-t^(j+1), j=0,...,6.
All coefficients remain integral and the common pole bound is respected.
Replacing the coefficient 2 in T by 1 gives TD=-t^-2 and is correctly
rejected. This is an independent finite orientation/nonunit control,
not a formal-series relation solver, native-category execution, or
proof of the all-index assertions.

Essential falsifiers remain:

- Drop compactness of P: id on F(C^(N)) is Q-null but cannot factor
  through a perfect intermediary.
- Keep only section rank: q_J above has rank-zero sections and is not
  Q-null.
- Replace a common pole bound by separate bounds for each coordinate:
  (t^-j)_j is in C^N but not (A^N)[1/t].
- Remove finite generation of the row-kernel: the stated finite matrix
  lift has no proof over that changed coefficient ring.
- Replace X_J by F(C^J): this silently assumes precisely the false
  cellularity assertion.
- Use only finite-prefix or split-tower terms: their Q-images vanish
  while the actual inverse limit retains a nonzero invisible quotient.

## 6. Scope, authority and remaining debt

All three main statements and the finite-deletion/compact-presentation
corollaries are supported under the exact inherited receiver guards.
No blocking fix is required. The phrase “H_J not compact in N” retains
the infinite-J guard; finite H_J=0 is compact everywhere.

The presentation is explicit as an infinite matrix-indexed construction,
not effective as a finite algorithm on arbitrary formal series. No
native Tor-amplitude, solid-flatness, dualizability, perfection of G_J,
finite probe sufficiency, or single-countable-generator claim follows.
All mapping degrees and the inherited admitted cardinalities remain.

For a new geometric defect, actual native finite-cell factors or
invisible-probe evaluations are still missing. Perfectoid realization,
effective descent and ComparisonNerve remain unsupplied; all standing
condensed hard gates remain open. The review is independent mathematical
reconstruction with finite companion evidence, not Lean verification.
Only main-agent adjudication changes authority.

