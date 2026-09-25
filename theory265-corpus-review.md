# Theory265 — exact-source and skeptical corpus review

Role: the fresh blind sentinel, reassigned only after its blind packet was
frozen. This is an advisory exact-source/geometric review, not main
adjudication or a theorem promotion. `automatic_promotions = 0`.
The corpus mirror was read-only; no downloads or sibling writes occurred.

Reviewed initial `theory265-hodge.md` SHA256:
`dc34276b5873e2e02da3a1fd3c0e1696f30acb95985726962e698880aa9db29c`.
The parent may separately append or revise its draft in response to this
packet; this pin records the inspected version, not a claim about later bytes.

## 1. Exact source contact and hypothesis ledger

Tokio Sasaki, *Limits and Singularities of Normal Functions*, arXiv:1809.05633,
mirrored TeX SHA256
`4cb32cbd2a536929c1af343b464813b75705534b341904843c0e19364e384764`.
The mirrored metadata does not specify a version suffix; its source archive
is pinned by `713b6778cfd9544312598c2af1e6c03a81418a4dd15d8ed53210e00e0626a8a1`.
No version number is inferred. Source path and metadata digests are in JSON.
Read the setup at lines 130–260 and 344–509, including the full relevant
statements and proof; initial title/author and metadata were also inspected.

| Source location | Exact content used | Receiver check/debt |
|---|---|---|
| 166–172 | Higher Chow groups use rational coefficients. | Matches the rational projector and degree-64 trace argument; no integral claim. |
| 206–211, 451–454 | For smooth projective fibres the positive-higher-degree generalized Hodge class vanishes, so the family is fibrewise primitive. | Explicitly state this step for n=1, rather than silently presuming admissibility. |
| 384–391, theorem `Zucker` | A global fibrewise primitive higher cycle on a smooth proper family yields an admissible normal function. | The graph-unit cycle is global on the punctured algebraic family; its smooth fibres are projective. Admissibility remains source-scoped. |
| 399–416, 425–449 | Semistable one-parameter setup, unipotent monodromy, and the two-term nearby complex with Tate shift. | Constructed S is regular/projective over the local base, with reduced SNC fibre. The cited exposition uses a projective base curve and then restricts to a disc; use its local restriction, not a claim that every other global fibre was resolved. |
| 466–491, proposition `cd for sing` | Boundary/cycle-class/singularity diagram, under n≥p or p≥d. | p=2,n=1,d=2 satisfies p≥d; the support-cohomology cycle class is required, not just a nonzero Chow boundary. |
| 493–501, corollary `Cor for sing` | Nonzero singularity iff its image under the displayed support-cohomology/homology detector is nonzero. | The new odd-projector/trace argument supplies independent nonvanishing in coinvariants. |
| 503–509 | The subsequent limit formula assumes zero residue. | Inapplicable to this nonzero boundary. |

The exact target is

    Hdg(Coker(N : H²_lim(Q(2)) → H²_lim(Q(1)))),

not an unqualified class in an arbitrary rational quotient. The algebraic flat
graph class with the Kummer twist supplies its Hodge type; its nonvanishing
may be checked in the underlying rational quotient.

**Normalization warning.** The source writes ν=ν_F−ν_Q at line 448 and the
opposite order in the proof at line 484. It also mixes connection-residue
normalizations after defining N=log T. Do not copy these signs as if they
were an independent normalization check. A positive loop, branch increment
one for log R/(2πi), and explicit Tate identification fix the local convention.
Changing the convention changes an overall sign, not the nonvanishing result.

## 2. Hostile review of the semistable model

The ordered global blowup argument survives the following checks.

1. At xy=uv, blowing up (x,u) has strict charts x=ua,v=ay and
   u=xb,y=bv, with R=uay and R=xbv. They are smooth threefold charts;
   the special fibres are reduced coordinate divisors. The exceptional
   locus over the node pair is a curve, not a new surface component.
2. A chosen global central component product is Cartier off the unresolved
   node pairs. At a node pair its first blowup chooses one small resolution.
   In the resulting regular total space every remaining reduced
   strict-transform component is a Cartier divisor locally, so later such
   blowups are identities there. This defeats the possible objection that
   independently chosen local diagonals might fail to globalize: the global
   order supplies the compatible choice and projectivity.
3. The original curves have no self-nodes or unidentified branches:
   Theory249's six smooth components and K_(2,4) graph give 64 distinct node
   pairs. Thus the local models cover all relevant singularities. The counts
   36 vertices, 96+64 edges, and 2·64 triangles describe the dual complex,
   not the full cohomology of the central surface.
4. An equivariant resolution is not required for the generic correspondence
   or local system. It would be a new obligation if an action on S itself
   were asserted.

The proper boundary comparison has the correct distinction between degree
and ramification: the generic plane-product degree on the R-base is 64;
the base norm sends R to −r, whose valuation is one. The resulting boundary
pushforward is 64β, not 128β. No flat map of reduced singular central fibres
was inserted. A nonzero Chow boundary alone still does not imply regulator
nonvanishing; the following detector is an essential additional argument.

## 3. Hostile review of the coinvariant detector

The inherited node action is (z,s,W)↦(−z,−s,W), fixing each node label
and each branch. On an annulus it rotates the core by π rather than reversing
its orientation. Picard–Lefschetz puts Im N in the τ-even subspace. Since τ
commutes with N, N vanishes on the odd subspace. The smooth genus-three
holomorphic basis gives odd dimension four over Q; this is also consistent
with the two odd elliptic H¹ limits and one even graph cycle.

The graph of j induces an invertible map on that four-dimensional odd part.
The first-factor odd projector removes both horizontal/vertical terms and
retains this graph tensor. On the full surface H², Künneth then gives
P_-- N=0 and P_-- γ_D=γ_D≠0. This is stronger than merely Nγ_D=0.
Trace commutes with monodromy, and Π_*Π^*=64 id, so P_--Π_* detects
γ_C. Thus a hypothetical γ_C=N_C x contradicts 64γ_D≠0.

No fatal mathematical obstruction was found within this bounded review.
Recommended clarifications sent to the parent: state fibrewise primitivity
and the Hdg target explicitly; replace the draft's visually identical
starred push/pull symbols by Π_*Π^*; keep the Kummer sign convention explicit.
This is advisory reconstruction, not authority by agent agreement.

Cheapest controls: a nonzero vector in Ker N∩Im N must fail a merely
invariant-vector test; constants and R^0 have zero increment; R^k scales
the class; characteristic two cannot admit the rational odd projector;
a τ-action reversing or permuting the required vanishing cycles must cause
the asserted P_--N=0 guard to be rechecked; no future join pushforward is
assumed injective.

## 4. Orthogonal useful connection: diagram preservation is not detection

Read all 162 lines of Brav–Konovalov, *Beilinson–Parshin adeles via solid
algebraic geometry*, arXiv:2403.08472v3, `source/general_solid.tex`, SHA256
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The static finite-type Z-algebra scope is at 14–20; the failure of the discrete
embedding to preserve products is explicit at 21–26; lemma
`lem-tensor-vs-prods` at 117–129 and its proof through 162 require a compact
tensor factor and a uniformly cohomologically bounded-above family.

**Candidate mechanism, not an existing Hodge-to-solid bridge:** once a
diagram and its monodromy-annihilating detector are supplied in the actual
solid receiver, exact tensor transports its finite cone/fibre equations.
Under the source's compactness/uniform-bound hypotheses it also transports
the product/shift description of a sequential limit. This can preserve the
*equations* of a certificate without preserving its *nonzero value*.

For an exact hostile take A=Z[1/2], N=0, detector id_A, and γ=3∈A.
The compact perfect coefficient E=A/3 sends γ to zero although the diagram
and detector identities survive; 2 and 64 remain invertible. Therefore
compactness is not a conservativity/nonvanishing certificate. Require a
separate faithful/conservative coefficient condition or an explicit surviving
value, and a supplied realization in solid modules. No Hodge realization,
ordinary-product completion comparison, or perfectoid descent is constructed
by this contact. Its useful output is a portable guard and a cheap hostile,
not a benchmark discharge.

## Conclusion

The source and local mathematics support the proposed scoped singularity
route after the stated clarifications. All 15 standing hard gates remain
open; the resolved octic join and its nearby/trace compatibility remain a
separate receiver. Neither indecomposable regulators nor global Hodge cycle
coverage follow. No authoritative atlas/grammar/manifests were edited.
