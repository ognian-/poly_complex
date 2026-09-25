# Theory269 solid exact-source/adaptation review

Fresh source role: independent solid attacker and exact-source reader;
advisory only, `automatic_promotions=0`. Baseline
`33ab367f6ba307a31ec868f85157ea780819ee3c`.

The parent signaled that `theory269-blind-halo.md/json` were frozen before
the source was opened. Their digests at read time were respectively
`d618449918e70d1acd3ae61b9370ef79eeb4bf807f01c03e6d5ed35a75f70c06` and
`5aa882a90ba09999ae032d4b840f051e532ec52462adce1c77f0431487850606`.
All 163 lines of the mirrored primary source were freshly read:
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`.
SHA256 `ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
No sibling corpus file was downloaded, rewritten, or managed.

Source: Brav–Konovalov, *Beilinson–Parshin adeles via solid algebraic
geometry*, arXiv:2403.08472v3. This packet preserves the following
mathematically distinct imports.

| Anchor | Exact source scope | Use and guard |
| --- | --- | --- |
| 15–26 | Static commutative base A finite type over Z; fully faithful continuous symmetric-monoidal discrete embedding, not general infinite-limit preserving | A=B=Z[t,(1+t)^-1]; C and U remain coefficients inside the fixed receiver |
| 27–34 | Solid products of copies of A are compact generators; tensor formula on these generators | Inherited compact-E construction only; not dualizability or flatness of all compact objects |
| 117–125, `lem-tensor-vs-prods` | Compact tensoring coefficient and uniformly cohomologically bounded-above family | Preserved as Theory268's different sufficient route; **not invoked** for Theory269's positive-growing family |
| 137–138, proof of `lem-ab6-for-complexes` | Standard t-structure left and right complete; products and filtered colimits exact | Local-finiteness proof, separatedness, and finite E cohomological amplitude |
| 140–163 | Product lemma proof uses a common upper bound and truncates leftward | No extension to arbitrary upper-unbounded factors is attributed to this proof |

## Receiver-local reconstruction

The local-finiteness argument is independently proved, not quoted: when
input factors and their L-images both have cohomological lower bounds
tending to +infinity, the canonical coproduct-to-product maps are
equivalences by t-structure separation. Tensor preserves coproducts,
so it preserves this particular product. For C[-k], the input is in
degree k and output E[-k] has finite-window support [k-1,k+1].

The finite bound on E comes from a specific inherited model: products of
the two-term B--t^n->B resolutions lie in degrees[-1,0], and their Roos
fiber lies in[-1,1]. This uses the source's t-exact products. It does
**not** prove that E tensor - has a uniform Tor-amplitude on all inputs.
No lower-escaping claim for arbitrary LN_k is assumed from a lower-
escaping claim for N_k.

The countable outer obstruction is a new stable-category calculation:
for the product-exchange cofiber F with its induced bonding shift s_F,
O=fib(1-s_F). A nonzero F alone therefore cannot settle O. Its
cohomology has the stated kernel/cokernel short exact sequence, but no
arbitrary solid-object cohomology evaluator is supplied.

The growing nilpotent tower is a new literal matrix construction. Each
coordinate has a finite Roos inverse because J_(k+1)^(k+1)=0. Taking
products of coordinatewise inverse limits is legitimate because limits
commute. The nilpotence bound depends on k and grows without bound;
every fixed target stage sees only finitely many k. Adding persistent
C[-k] coordinates makes the actual limit nonzero and upper-unbounded.
The source is not asked to provide the bonds, coherence, or this limit.

For the hostile version, changing exactly one persistent coordinate's
Jordan block to identity gives the surviving defect D(U)^(h+1)[-h].
Its nonzeroness is inherited from the explicit denominator witness,
not inferred from Gamma being conservative. The outer exchange still
succeeds; the completion comparison now fails. All t-power reductions
kill this defect and cannot detect that failure.

## Bounded conclusion and residual

The previous positive-shift unit-constant family is now proved, as is
an upper-unbounded nonzero limit with nonzero stage defects and zero
derived defect limit. No arbitrary upper-unbounded exchange theorem,
explicit nonzero O, classification of all cohomologically pro-zero
towers, new analytic-ring structure on C, native perfectoid descent,
ComparisonNerve, or Lean verification is asserted. The source/product
lemma is retained under its original hypotheses. All receipts and
controls are one lineage for learning purposes. Main owns independent
review and any atlas or grammar promotion.
