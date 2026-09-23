# Theory 253 — source-pinned ambiguity and page-two pilots

The read-only [corpus packet](theory253-corpus-packet.md) pins six source
versions and separates source theorems from proposed atlas adapters. We
checked the relevant primary TeX directly in the mirror; the mirror was not
changed. Two new finite examples were then reconstructed in
[`theory253_corpus_pilots.py`](apoly/theory253_corpus_pilots.py) with exact
tests. Their authority is **receiver-local computation**, not proof of the
source papers or a transported theorem.

Gildea's [arXiv:2609.24924v1](https://arxiv.org/abs/2609.24924v1),
Proposition `higher-rank-truncation` and Theorems
`grassmannian-classification` and `split-grassmannian-classification`,
motivate a hostile to truncation-as-reconstruction. The independent finite
receiver is the split radical-square-zero two-arrow quiver over `𝔽₂`.
Its projective at the source has terminal `𝔽₂²`; a rank-one quotient is a
nonzero linear functional `𝔽₂²→𝔽₂`. The three arrow pairs `(1,0)`, `(0,1)`,
and `(1,1)` are nonisomorphic because both vertex spaces are one-dimensional
and `𝔽₂^×` is trivial. Yet every quotient has the same sole proper radical
truncation, the simple source module. Thus the terminal ambiguity fibre has
three points, `|ℙ¹(𝔽₂)|=3`. This is an orthogonal exact hostile for any
provenance compression that mistakes all proper truncations for a unique
terminal completion. It does **not** assert an equivalence between modules
and ETP proof histories.

Boffo–Fiorenza's [arXiv:2609.24781v1](https://arxiv.org/abs/2609.24781v1),
Lemma `towards-spectral` and Proposition `in-diff-n`, identify the page-`n`
zig-zag `d₁Kd₁⋯Kd₁` only after the page-survival quotient; operator-order
conclusions need additional module guards. Our four-generator bicomplex has
`d₀(c)=b`, `d₁(a)=b`, `d₁(c)=d`, and `K(b)=c`, with bidegrees
`a=(0,1), b=(1,1), c=(1,0), d=(2,0)`. Exact matrix checks give
`d₀²=d₁²=d₀d₁+d₁d₀=0`, `d₀K+Kd₀=1−π`, and the three strong side conditions.
The first-page differential on `E₁=⟨a,d⟩` is zero, so `E₂=E₁`, while
`d₂=[d₁Kd₁]` sends `[a]` to `[d]` nontrivially. Here `A=ℚ` and
`rank_A E₂=2`, so the source's rank-one BV conclusion is **not** invoked.
The useful adapter is the guarded page-survival construction, not a generic
claim that HPL transfer automatically creates a BV algebra.

Both tests pass via `python3 apoly/test_theory253_corpus_pilots.py -v`.
These examples enrich search with a precise ambiguity-hostile and a
constructive unlike page-two mechanism. They have not discharged any
standing benchmark or become automatically executable general atlas rules.
