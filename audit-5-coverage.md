# Audit-5 coverage ledger

Status: complete through Work 108.

This is a versioned successor surface.  It does not replace
`audit-4-coverage.md`, `theorem-ledger.json`, or `theory-1.md`.

## Stage coverage

| Work | experiment | disposition | evidence | retained boundary |
|---:|---:|---|---|---|
| 99 | `exp114` | computed contract | `apoly/post_audit4_contracts.py`; `work-99.md` | 11 states, 16 generators, 65,536 candidate presentations; no soundness or connectivity verdict yet |
| 100 | `exp115` | proved atomic soundness | `apoly/tetra_generator_validation.py`; `work-100.md` | all 16 generators preserve exact facewise `Phi` and carry certified identity lifts; no subset connectivity verdict |
| 101 | `exp116` | proved finite-universe minimum | `apoly/minimal_generator_search.py`; `work-101.md` | all 65,536 masks classified; minimum 2 generators; exactly masks `0x0011`, `0x0082` co-minimal; select `0x0011` |
| 102 | `exp117` | constructed v2 presentation | `apoly/versioned_geometric_presentation.py`; `work-102.md` | mask `0x0011`; 2 reversible/4 directed horizontal cells; finite computad; exact two-step K0/G(empty) path |
| 103 | `exp118` | K0 proved; universal v2 normalization refuted | `apoly/versioned_geometric_normalization.py`; `work-103.md` | old tetra witness repaired; certified all-zero octahedron supplies exact six-vertex replacement obstruction |
| 104 | `exp119` | v2 semantic kernel refuted | `apoly/versioned_kernel_classification.py`; `work-104.md` | repaired K0 pair connected; O0 and every all-zero n-gonal bipyramid (`n>=3`) detector-separated from `G(empty)` |
| 105 | `exp120` | exact positive/negative path objects | `apoly/versioned_kernel_paths.py`; `work-105.md` | K0 shortest full-v2 length 2; O0 excludes every finite length by invariant; no uniform reachable-pair bound |
| 106 | `exp121` | `OPEN` / `OPEN` / `OPEN` | `apoly/versioned_geometric_coherence.py`; `work-106.md` | finite v2 computad and convergent forward ground subsystem; mixed fillers, globular comparison, and finite homotopy basis absent |
| 107 | `exp122` | v2 component map noninjective | `apoly/versioned_geometric_uapoly.py`; `work-107.md` | barPhi_v2 well-defined and onto im(Phi); K0 merged; O0/G(empty) distinct classes with common image zero |
| 108 | `exp123` | complete capstone | `apoly/post_audit4_capstone.py`; `theory-2.md`; `theorem-ledger-2.json`; `audit-5-reviews.json`; `work-108.md` | frozen ancestry verified; nine canonical reports rebuilt; two local review lanes audited without an external-human claim; exp114--exp122 replayed sequentially from distinct clean caches |

## Work-99 contract commitments

| commitment | exact value |
|---|---|
| frozen predecessor | commit `e573d89`, `M_total/Work85/v1` |
| successor family | `M_total/post-audit4/tetra-zero/v2` |
| endpoint words | `0000 -> 0011` |
| state count | `11` |
| reversible generator count | `16` |
| candidate-presentation count | `65,536` |
| minimum order | generator count, then lexicographic generator-ID tuple |
| baseline digest | `9734fa88100570df645cac14b1fe33969a5599178d8cfcc2a25c02617ef26317` |
| universe digest | `3af1dd8f79ee4b1e94cf65d958f4947cb81858414ced4c7d7b779d1e876f19ca` |
| campaign-contract digest | `a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3` |
| independent stream digest | `d197e8539cd3502071785db4a6c9446d2a78276c7448f32ab5b9090511173639` |
| `exp114` | `70 PASS, 0 FAIL` |

## Work-108 completion obligations

- Works 102--107 use new version identifiers and do not overwrite a
  Work-84--98 object or verdict: **verified**.
- `theory-2.md` and `theorem-ledger-2.json` are distinct successor surfaces:
  **verified**.
- The exact fifteen-file Audit-4 baseline remains unchanged: **verified**.
- Every Work-99--107 report and artifact commitment is independently rebuilt:
  **verified**.
- Fresh two-lane local review records are bound without claiming an external
  human signature: **verified**.
- `exp114` through `exp122` use sequential distinct-cache replay and fixed
  summaries/certificates under `exp123`: **verified by the final gate**.

## Work-100 atomic validation commitments

| commitment | exact value |
|---|---|
| semantic certificates | `16/16` proved exact facewise |
| audited face endpoint products | `128/128` literal zero (`64` faces times two endpoints) |
| certified-carrier lifts | `16/16` proved identity lifts |
| changed semantic decoration codes | exactly `1` per generator |
| common carrier digest | `f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70` |
| accepted/rejected partition for Work 101 | `16/0` |
| certificate-vector digest | `60a381286d7590d82f0a20b73d42ca235b6680c3f4433ae371ae43f61620a288` |
| report digest | `d5fc7583ad17eced3a692b7ea8c302da65c4d2e3edee95eb243f34306d9637e3` |
| `exp115` | `62 PASS, 0 FAIL` including fresh `exp114` replay |

## Work-101 exhaustive-minimum commitments

| commitment | exact value |
|---|---|
| semantically/carrier-sound candidates | `65,536 / 65,536` |
| connected/disconnected presentations | `35,082 / 30,454` |
| minimum successful generator count | `2` |
| lower-rank failures | all `17` size-zero/size-one masks |
| complete co-minimal masks | `0x0011`, `0x0082` |
| selected Work-102 mask | `0x0011` |
| selected path | `0000 -> 0001 -> 0011` |
| reachable-table digest | `80aa7f9398e751e7e5207f6a5040564a40a83a1bc9d0678b09bec43e744702ba` |
| connected-bitset digest | `91bef992a6d7eded048ed026a333fb5613405072b0470bb2d5703e15c0d7a02c` |
| classification-stream digest | `7ce403dd10d99ef1ff2aeb0e704ffafaafe45e1eff6a2bc8b6172a5b956ba2ee` |
| census/frontier/report digests | `c4eb1638...246b7e`; `711d71c1...d624f`; `10cb5387...71425` |
| `exp116` | `56 PASS, 0 FAIL` including fresh nested predecessor replay |

## Work-102 versioned-presentation commitments

| commitment | exact value |
|---|---|
| accepted identifier | `M_total/post-audit4/tetra-zero/v2/candidate-0011` |
| horizontal families/directions | `2 / 4` |
| vertical schemas / structural equations | `4 / 2` |
| horizontal locality | fixed ground closed tetrahedron; no context whiskering |
| path | `0000 -> 0001 -> 0011` |
| profile trace | `(12,0,0) -> (9,3,0) -> (6,6,0)` |
| horizontal digest | `16dbbaf042ba42a00012aff1748994888554076aae02fe2d0d9d7d473b6d5c7c` |
| computad digest | `21bdf53e795749add7a2a1730c80e94d9afe56184b8f616ef090c83922e84fc1` |
| total-presentation digest | `08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1` |
| endpoint-path digest | `d5833105985f710717c3c24304bcb559869de84ef43bf5cb8226fb9b3e8aa52a` |
| report digest | `05ae97166ca72370b358e429a05f3a7f7f606a0373c403000c6e313e54663eae` |
| `exp117` | `71 PASS, 0 FAIL` |

## Work-103 versioned-normalization commitments

| commitment | exact value |
|---|---|
| exact K0 disposition | `proved-for-exact-K0` by the Work-102 two-step path |
| universal v2 disposition | `refuted-for-Mtotal-v2` |
| replacement source | certified all-zero octahedral macroball `(V,E,F)=(6,12,8)` |
| replacement source/target `U`, `Phi` | empty/empty; `0/0` |
| separation | six-vertex semantic fibre cannot enable exact four-vertex ground horizontal cells |
| occurrence theorem | retained independently; no geometric coercion |
| occurrence import digest | `94539a0932a95c88a0fec5fa81e7f80f9c670a8f9c8b9aace96cc17611377a00` |
| K0 repair digest | `a9dadd43ec0c7d56d85e6300ba9c3eea92bb643ed8932be7aa2c65899a238b5f` |
| replacement witness digest | `ca586627f176cd4896864eee10f62270854fa0fc569e97f2d6fbe1a272c41390` |
| report digest | `93ee69b8f9b475d521ae58520bad56e398416cf1813f823680d9b8333cde34e9` |
| `exp118` | `68 PASS, 0 FAIL` |

## Work-104 versioned-classification commitments

| commitment | exact value |
|---|---|
| fresh detector | collapse the three selected ground objects; outside retain semantic `(V,E,F)` and exact boundary-invariant digest |
| step coverage | 4 vertical schemas, 4 directed horizontal cells, 2 structural equations; arbitrary finite paths |
| former K0 status | `connected-not-a-v2-counterexample` |
| decisive pair | certified O0 and `G(empty)`; equal `U=empty`, equal `Phi=0`, distinct detector values |
| parametric support | every all-zero `n`-gonal bipyramid for integer `n>=3`; shapes `(n+2,3n,2n,6n,6n)` |
| selected branch | `negative-for-Mtotal-v2`; no all-finite-presentations quantifier |
| invariant digest | `4fc57b6f084070a1899ae3969524c998ee5788053153e6bfb56cc41accc08bbc` |
| counterexample digest | `d1f779031a615cd32bdcc16ce0ed96fdde895d6b716c70245d34ff743e33441e` |
| family digest | `b6893390d51d01d46751bbf70dc46e150edacf0ba6af54787a0b118c0d81f3d1` |
| decision/report digests | `e5e90a2e...e2017d`; `2cf6f0ec...078b8` |
| `exp119` | `77 PASS, 0 FAIL` |

## Work-105 versioned-path commitments

| commitment | exact value |
|---|---|
| positive path | typed certified `0000 -> 0001 -> 0011`; no context or whiskering |
| full-v2 lower bound | one-count changes `0` under vertical/structural steps and at most `1` under horizontal steps; endpoint change `2` |
| exact positive distance | `distance_Mtotal/v2(K0,G(empty)) = 2` |
| negative path object | O0 to `G(empty)`; search-free invariant proof excludes every finite length |
| all equal-`Phi` finite bound | false for exact v2 because O0 has no finite path |
| remaining reachable-pair bound | `open-outside-exact-endpoint`; no uniform value supplied |
| step digests | `7eff1436...2ea0`; `71036436...79c6` |
| minimality/positive digests | `5341d586...4673`; `6267b44e...1d6e` |
| negative/bounds digests | `ae185a5a...a2e5`; `c9ea9414...ce23` |
| report digest | `8502c05183b1df2435f1afebbecbf0505b0a022e42f30ab423333d005687e6f0` |
| `exp120` | `80 PASS, 0 FAIL` |

## Work-106 versioned-coherence commitments

| commitment | exact value |
|---|---|
| finite computad counts | vertical `4`; horizontal families/directions `2/4`; structural `2`; ground objects `3`; labels/contexts/whiskers `2/0/1` |
| scoped horizontal result | forward `0000 -> 0001 -> 0011` terminates and is confluent; full inverse set has one unfilled peak |
| critical-family totals | 7 rows; 130 formal pairs; 5 retained boundaries; 0 admitted fillers |
| Audit-4 controls | one vertical and two equation boundaries only; no filler or conclusion transfer |
| role gap | no full vertical orientation, full convergence, derived `S`, or complete fillers |
| globular gap | source double coherence not established; quotient not constructed; homotopies incomplete |
| global dispositions | double `OPEN`; globular `OPEN`; FDT `OPEN`; no non-FDT claim |
| profile/ground digests | `19be398c...4e4d`; `b154a315...0cfa` |
| controls/role/globular digests | `dccb422c...1fcf`; `b546301a...a1a6`; `270a5182...5f80` |
| report digest | `564b2f33badffe5e7cd027ccbbc6e00aa19de9fa436f3e95d9679036ef8cfca8` |
| `exp121` | `94 PASS, 0 FAIL` |

## Work-107 versioned-component commitments

| commitment | exact value |
|---|---|
| step soundness | all 4 vertical, 4 directed horizontal, and 2 structural generators preserve semantic `Phi`; arbitrary finite-path induction |
| component relation | exact equivalence closure on declared certified fibres; arbitrary finite length/intermediate carrier size |
| former K0 pair | one component by exact length-two path; not reused as counterexample |
| decisive pair | O0 and `G(empty)` have equal `Phi=0` but distinct v2 detector/component classes |
| induced map | well defined and onto implemented `im(Phi)`; not injective |
| selected verdict | `refuted-injectivity-for-Mtotal-v2`; no all-finite-locality claim |
| coherence cross-link | double/globular/FDT remain `OPEN`; no implication in either direction |
| soundness/relation digests | `d67f15d7...b085`; `953fbf02...872d` |
| merged/witness/map digests | `808add9b...d208`; `96753c62...3eca`; `f58db640...2e29` |
| report digest | `9d13a884cadb707d40ad8648694364231e5d532fde846888d12bb560494235e1` |
| `exp122` | `101 PASS, 0 FAIL` |

## Work-108 capstone commitments

| commitment | exact value |
|---|---|
| frozen Audit-4 ancestry | commit `e573d89`; baseline digest `9734fa88...6317`; 13 exact files and 2 prefix-frozen ancestry surfaces |
| successor surfaces | `theory-2.md`; `theorem-ledger-2.json` with 12 exact records and 5 explicit open debts |
| review surface | `audit-5-reviews.json`; 9 ordered records; two independent local computational lanes; no external-human signature asserted |
| predecessor artifact manifest | 27 byte-exact files: 9 production modules, 9 experiments, 9 Work logs |
| canonical reports | Works 99--107 rebuilt and matched to all 9 fixed report digests |
| replay order | `exp114` through `exp122`, sequential only |
| cache policy | 9 distinct fresh external roots; dedicated pycache, temp, and XDG subtrees |
| deterministic environment | `PYTHONDONTWRITEBYTECODE=1`; `PYTHONHASHSEED=0`; distinct `PYTHONPYCACHEPREFIX`, `TMPDIR`, `XDG_CACHE_HOME` |
| fixed predecessor summaries | `70,62,56,71,68,77,80,94,101 PASS`; total `679 PASS, 0 FAIL` |
| structural certificate | `0852193e526014530fafe02be1f788103867a32038997dd5236df9c288c3757d` |
| final gate | `exp123`; exactly `72 PASS, 0 FAIL` required |
| retained dispositions | exact K0 repair/distance proved; universal normalization, v2 kernel completeness, and component-map injectivity refuted; double/globular/FDT `OPEN` |
