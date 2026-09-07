# Semantic fingerprints are retrieval coordinates, not proofs

Status: exhaustive over 559 ground productions. Date: 2026-09-07.

Each rule receives two fingerprints.  The exact index hashes its ordered
input boundary, output sort, full guards, rank effect, residual, authority
class, and evidence pointer.  All 559 exact fingerprints are distinct.

The coarse index intentionally forgets most structure and keeps only

\[
 (\text{arity},\text{output sort},\text{authority class},
   \text{residual bit},\#\text{guards}).                    \tag{RSF.1}
\]

It yields 545 values.  Ten collision buckets contain 24 rules, with one
bucket containing five.  Nine collision buckets include genuinely different
input interfaces; the remaining pair has the same interface but different
exact rule data.  For example, several constructions output `Response`, but one
starts from a Laplacian and boundary, another folds an existing response,
and another glues a response family.

Thus the fingerprints have complementary uses:

\[
 \begin{array}{c|c}
 \text{coarse}&\text{retrieve nearby or potentially substitutable rules}\\
 \text{exact}&\text{deduplicate identical stored records}\\
 \text{native checker}&\text{decide a proposed mathematical relation}.
 \end{array}                                                \tag{RSF.2}
\]

Neither hash is a semantic completeness theorem.  The 24 coarse collisions
are an executable counterexample to “matching fingerprint proves equality.”
Conversely, differing exact hashes do not prove inequivalence: two proof
paths may establish the same map through different evidence.

These coordinates make search faster without shrinking the global relation
complex.  All proof paths remain stored, and fingerprints index them from
several resolutions.

> **Freeze evidence, not ontology.**
