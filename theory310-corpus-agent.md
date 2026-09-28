# Theory310 — independent curve-normalization source audit

Advisory exact-source, atlas-adapter and orthogonal-reader packet. Corpus
opened only after the blind packet was frozen. The mirror was read-only;
no source download, atlas mutation, search replay or promotion occurred.
`automatic_promotions=0`.

## Verdict

The rank-one normalization in `theory310-prym.md` is valid under the actual
Theory309 rational Chow retract and realization-rank premises. It proves
an isomorphism of each even boundary summand with the appropriate Tate
object, not equality with a previously chosen standard point projector.
Nilpotence is applied on the ordinary smooth-projective curve motive, not
asserted for every relative motive. This is a substantive strengthening of
the existing curve retract; its source-dependent step is not independently
reproved or Lean-verified here.

## Exact pinned passages

Guletskii–Pedrini, `math/0303170v1`, mirrored at
`../poly-assist/sources/arxiv/math-0303170v1/source/paper.tex`, SHA256
`921f3c35bf23385cbd8bc8f2c9c45d4da8a3dfd5f3a15f9cfb6394ac70d1d267`:

- Lines42–48 and63–81: characteristic-zero smooth projective motives,
  rational coefficients, twists and the Lefschetz object.
- Lines100–119: Weil realization; ordinary Betti realization is allowed
  over C; homological triviality is the cycle-class kernel.
- Lines486–495, theorem label `th2`: a homologically trivial endomorphism
  of a finite-dimensional rational Chow motive is nilpotent. The source
  cites Kimura7.2 for the proof; this is source authority, not a proof supplied
  by this campaign.
- Lines529–538: finite direct sums and direct summands preserve finite
  dimensionality. Lines560–575, theorem label `prop4(i)`: smooth projective
  curves have finite-dimensional motives.
- Lines507–524 distinguish choice-dependent Chow projectors from isomorphism
  classes of motive summands. No point-dependent Betti class is inferred.

*Fourier duality on compactified Prym fibrations*, `2609.31604v1`,
`../poly-assist/sources/arxiv/2609.31604v1/source/main.tex`, SHA256
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`:

- Lines1041–1057 define relative correspondences using dimension of the
  target, allow proper nonflat maps, give composition, and declare twist
  difference `m-n` for morphisms of relative motives.
- Lines1063–1073 retain cycle-class compatibility with proper pushforward,
  refined Gysin and composition; lines1078–1082 give shift `[2n]`.
- Lines1331–1337 give actual Fourier-component degrees; here h=2,h_eta=1
  yields `deg(G_i)=i-1`, `deg(Ginv_(4-i))=1-i`.

The latter definitions use **complex** Chow coefficients. The rational
preimages and faithful coefficient descent are supplied by Theory307's
exponent-two construction and Theory308's actual rational Chow identities;
they must not be retrospectively attributed to an unrestricted rationality
theorem in the source. The corrected Theory309 source projector is `vdu`,
not generally `vu`; the degree16 atlas transfer is retained, not replaced
by a coarse quotient. These baseline proofs were inspected, not replayed.

## Independent reconstruction and receiver adapter

The two components of D are smooth projective elliptic torsors over C, so
points of degree1 can be chosen and h(D) is a finite direct sum of
finite-dimensional curve motives. D maps constantly to zeta in B. Thus
`D x_B D = D x D`, and the relative composition of its degree-zero
endomorphisms agrees with the ordinary curve correspondence composition.
This identifies the actual nilpotence receiver. The Tate source is a
proper point motive **supported at zeta**, with the appropriate degree and
twist; it is not the relative unit h(B).

For i=1,3, let Q be the actual idempotent on D with realization rank1
concentrated in the specified even degree. Component/point maps j_a,p_b
identify its even-degree realization with a two-by-two rational matrix.
Because End(T)=Q and its realization is faithful, each scalar
`m=p_b Q j_a` is an actual rational Chow scalar. A nonzero matrix entry
exists. Set `u=Q j_a`, `v=m^-1 p_b Q`, `P=uv`.

Then `vu=1`, `P^2=P`, and `QP=PQ=P` in Chow. The rank-one realization of
P equals that of Q on that even degree, and both vanish on all other
degrees. Hence `N=Q-P` is homologically trivial and idempotent. GP's
nilpotence gives `N^r=0` for some r; idempotence gives `N^r=N`, so N=0.
No computable exponent or universal Chow-equality decision procedure is
claimed. Actual four-entry scalar evaluation was not performed here.

Composing with the existing A'_i,B'_i gives normalized forward/backward
maps satisfying `UV=D_i`, `VU=1`. All source twists1-i remain: for the
even target corners the realizations are Q(-1) and Q(-2). The odd rank2
H1 corner does not pass this rank-one Tate argument.

## Hostiles, residuals and orthogonal surprise

Zero pivots are rejected; a nonzero entry must be selected rather than
assuming a diagonal entry or integral inverse. Integral Chow coefficients,
missing geometric factor maps, an arbitrary non-finite-dimensional motive,
or a projector with additional odd realization all fail the stated inputs.
The relative family M need not be projective over C: no nilpotence theorem
is applied to h(M).

The reusable orthogonal mechanism is **an idempotent residual in a nilpotent
realization kernel vanishes**. It can audit other projector repairs only
after their native category supplies the nilpotence hypothesis. Without it,
projection `Q x Q -> Q` hides the nonzero idempotent (0,1), so equality
after an observer alone is insufficient. This is an algebraic hostile, not
a purported counterexample among finite-dimensional Chow motives.

There is no blanket transport to integral lattice quotients, formal jets,
condensed completion, or non-Fermat geometry. New octic/Prym correspondence,
odd-corner normalization, full cycle spanning and all15 broad benchmark
gates remain outside this audit. Historical-source reopening ran; no new
corpus-wide scan was required or performed.

## Final-draft freeze

The working draft of `theory310-prym.md` was re-read in full while
`HEAD=cd7de281d`, after the explicit constant-support adapter was added.
The proof file was not yet committed at that HEAD.
Its SHA256 is
`637850035a6aa47fb9af8a5a817d1f25b6c6bcb3ad447f22701f3fcf2763d467`.
The adapter identifies absolute h(D) and the point-supported Tate object;
the audit passes for this version under the stated inherited premises.
