# Octic manuscript update for review

[manuscript-v2.md](manuscript-v2.md) extends the frozen
[Theory437 manuscript v2](../../theory437/paper/manuscript-v2.md).
This is an advisory paper draft: **user acceptance is false**, paper review
and root admission remain pending, and automatic promotions are zero.
The [independent mathematical review](../review-math-octic/advisory-v1.json)
is PASS for the scoped octic and moving results. Its
[append-only manifest v2](../review-math-octic/manifest-v2.json) includes the
[explicit coefficient clarification](../review-math-octic/coefficient-formula-clarification-v1.md).
That mathematical review does not itself review this manuscript.

The abstract, main theorem and scope now include the full rank 36 ambient
primitive residual lattice and its rank 37 extension by the hyperplane square.
Section 8A gives the integral realization argument, eight arithmetic actions,
fixed rank six and transfer index 256, the original marked integral plane and
index-two moving pair, explicit central integral cycles and sharp denominator
eight, and actual generic rational cycle descent preserving bound 16384.
The earlier geometric and rank-eight arguments remain in the paper; their
historical source files are unchanged. Old local links now point to their
Theory437 locations. The [claim crosswalk](claim-crosswalk-v2.md) identifies
the proof, exact certificate and review for each claim.

The mathematical source priority for the underlying characters and their
algebraicity remains with Aoki and the classical constructions. The particular
integral comparisons and explicit arithmetic cycle formulas are candidate
paper contributions. No exhaustive novelty search is represented here.

From the repository root, the separately callable finite checkers accept
new supplied inputs under their pinned guards:

```sh
python3 campaign-code/theory438/octic/full36_checker_v1.py \
  --input campaign-code/theory438/octic/requests/changed-valid.json
python3 campaign-code/theory438/moving/moving_integral_checker_v1.py \
  --input campaign-code/theory438/moving/requests/integral-changed.json
bash campaign-code/theory361/run-python.sh \
  campaign-code/theory438/moving/moving_deck_checker_v1.py \
  --input campaign-code/theory438/moving/requests/changed.json
```

The first two use Python exact integer and rational arithmetic. The third uses
the repository SageMath runtime. The geometric producers use exact number
fields, including \(\mathbf Q(\zeta_8,c)\), with
\(c=\zeta_8\cdot2^{1/4}\) and the positive real fourth root. The [octic service contract](../octic/service-contract-v1.json),
[moving guide](../moving/README.md) and
[independent runtime checks](../review-math-octic/runtime-checks-v1.json)
distinguish finite execution from the written analytic, homological and
descent arguments. The checkers do not promote atlas records, provide native
composition or establish proof-assistant verification. Rerun output-writing
producers only in a disposable copy preserving relative paths.

The principal remaining questions are the full Hodge lattice, integral Chow
field descent beyond norm images, Chow kernels, deformation of the central
integral witnesses, optimal moving denominators, other marked components,
singular specialization and the separate degree 64 inverse corrections.
Neither flat classes nor invariant classes supply these missing constructions.

Separate K3 companion calculations are deliberately kept outside this paper:
the [actual quotient proof](../root/k3/actual-kummer-proof-v2.md),
[explicit donor cover](../root/k3/explicit-donor-cover-v2.md), and
[explicit degree-three isogeny](../root/k3/explicit-three-isogeny-v1.md).
They retain their own receivers, proofs and review boundaries.

[editorial-validation-v2.json](editorial-validation-v2.json) records historical
byte preservation and local-link checks. [draft-manifest-v2.json](draft-manifest-v2.json)
pins this draft, its claim evidence and the inherited manuscript. This packet
changes no authoritative aliases, work records, atlas, grammar or source mirror.

This additive revision addresses P438-O1–O3 from the
[bounded paper review](../review-math-octic/paper-review-v1.json): number-field
wording, the central-lift review link and the deck-output description. The
[historical v1 packet](draft-manifest-v1.json) retains its original bytes and
references. Narrow acceptance of these editorial corrections remains pending;
no mathematical claim or authority boundary changes.
