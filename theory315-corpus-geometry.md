# Theory315 — post-blind geometry/path source-adapter packet

Role: exact-source adapter plus orthogonal receiver comparison. The
[blind packet](theory315-orthogonal-blind.md) and its explicit cup-one
candidate were frozen before these sources were read. Baseline
`6ad629b9e1cdc4e23a3ef273299922ff79f950f2`; advisory only;
`automatic_promotions=0`. All mirror access was read-only. No downloads,
metadata edits, or mirror ownership changes occurred.

## 1. Kimura: retain the relative cap mechanism; change the chain domain honestly

Exact source: `../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex`,
lines335–835, including the complete local cap proof, admissibility,
subdivision, relative support, and subsequent commuting-face statements.
The mirrored metadata identifies arXiv1907.01699v2, revised2020-05-20,
retrieved2026-09-12.

- Source archive SHA-256:
  `768de899277912b76b00c28cf2c0a28c605faef02641f7c36b2c331ba05e4bfa`.
- TeX SHA-256:
  `8e3079d58409c47307a334f121f2267b1383d002ffdf355236ec9a959e4d1ddc`.

The premises are smooth projective complex X, a closed D, strict
normal-crossing face divisors, compatible semialgebraic triangulations,
and the admissibility condition
`dim(S intersection(H-D)) <= dim(S)-2 codim_C H`. The admissible chain
complex additionally requires the ordinary boundary to satisfy that
condition. Good triangulations make every face union full; a good ordering
makes each selected face terminal.

The source's `def:simplicial cap product`, `boundary formula`, and
`basic property of face map 1` give the precise local mechanism that survives
our receiver change: front caps with even closed integral Thom cochains
commute with ordinary boundary and land in the selected face, including
the relative quotient by D. The support argument is explicit in the source,
not deferred to a black-box moving theorem. It matches the independently
reconstructed formula and signs in Theory315.

The source does **not** assert arbitrary simplex cap commutation. Its later
choice and subdivision statements restrict to admissible chains and delegate
proofs to PartII B.2–B.3; its commuting-face limit statement is displayed
over Q and delegates to PartII B.4. The subsequent double-complex display
returns to Z. The same coefficient pattern noted in Theory313 remains;
this packet does not resolve it by inference. The moving lemma is likewise
a source theorem with its proof delegated elsewhere, not a newly produced
native moving algorithm.

### Receiver-local adaptation

Theory315 deliberately changes from admissible chains to all chains of the
fixed finite model. Its new h is a supplied integral cup-one cap, with
`boundary h+h boundary=cap commutator`. It therefore constructs a homotopy-
coherent two-face total complex instead of claiming that the source's strict
face functor extended automatically. The literal suffix support argument
also proves relative descent of h; this is new receiver-local mathematics
checked against the source's support premise, not quoted as a source theorem.

The local graph comparison keeps the source's forward direction:
an actual algebraic graph and its actual faces have explicit relative
topological chains. No source passage supplies a backwards map from the
non-product PL ball to a Chow cycle. The strongest cheap falsifier is the
retained hostile simplex: its uncorrected square remains a nonzero corner
even after quotienting by boundary B. This rejects both false all-chain
strictness and the claim that a relative label alone repairs it.

## 2. DB path/cone: coherence transfers only with the supplied same-object data

Exact source:
`../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex`,
lines550–745. Read the cone and endpoint-constrained path definitions,
`Delcomp-equiv-lemm`, `PDB-transf-prop`, and the complete displayed recursive
proof through its Bernoulli identities. This mirror path is unversioned;
the metadata identifies2609.21034 and retrieval2026-09-22, while the archive
digest agrees with the repository's pinned v1 pilot. Version authority is
that digest/pilot association, not an invented v1 directory.

- Source archive SHA-256:
  `c65dfffd7d846e225d485cbef9a755ab30c15b3e38a2033e72141498f7ba7604`.
- TeX SHA-256:
  `a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c`.

For an actual mixed Hodge diagram, the source supplies a commutative
polynomial-path algebra with endpoint conditions. The maps evaluation/
integration, affine inclusion and eta satisfy
`d eta+eta d=l ev-id`, `ev l=id`, and the normalized contraction side
conditions. The opposite sign from `dh+hd=id-ip` must be transported.
Products on the smaller cone can lose strict laws even when the supplied
path model is a cdga; coherence records the lost strictness.

This is a useful orthogonal comparison with Theory315: both constructions
retain a defect through a specified homotopy, but their directions and
receivers differ. The path construction transfers a product through an
actual contraction over rational/complex coefficient data. Our integral
construction repairs a face differential directly on a stratified relative
chain module. A cup-one table is not a same-object mixed-Hodge contraction;
conversely a scalar path contraction does not supply the integral geometric
corner-supported h needed here.

The previously recorded source coefficient issue remains visible on direct
reading: `b2=(t^2-t)/2` integrates to-1/12, inconsistent with its printed
`B_(k+1)` integral at k=2. The prior Theory314 reconstruction, not this
packet, supplies corrected transfer coefficients. No repetition of that
whole computational lane is needed for the current geometric construction.
The narrow new inference is that coherence can be transported only after
the actual receiver, sign convention and preservation data have been given;
similar diagrams do not supply those inputs.

Cheapest falsifiers: use the printed k=2 scalar coefficient without checking
the recurrence; replace eta by h without changing its sign; or claim an
integral/filtered geometric realization from the rational scalar interval.
None is accepted. No new filtered C-infinity, categorical-Kähler, DB-to-
cyclic, or mixed-Hodge result is promoted here.

## 3. Bounded conclusion and authority

Two pinned source mechanisms informed the adapter review: relative terminal
Thom support and same-object homotopy transport. The productive new geometry
remains the independently derived cup-one correction, its actual finite
relative-chain implementation, and the explicit local forward algebraic
comparison. Literature did not supply an automatic atlas edge or erase the
known obstruction. All benchmark hard residuals retain their earlier scope.

Source-scoped general results, direct source verification, new written
proofs, finite exact checks and selective Lean kernels are separately named
in `theory315-geometry.md`; agreement among them does not promote claims
without the main agent's receiver-local adjudication.
