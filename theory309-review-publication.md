# Theory309 — independent publication review

Status: **accepted — revised v2 publication within its stated scope**.
This review owns no global atlas, grammar, source mirror or configuration edits.
`automatic_promotions=0`. The mathematical source/grading review is separately
recorded in `theory309-corpus-agent.md`.

Initial review status was **revision requested; final acceptance pending the
revised publication**. Sections1–3 retain that finding and correction history;
Section4 records final acceptance of the regenerated artifacts.

## 1. Concrete pre-publication runtime finding

The original `apoly/theory309_selection.py`, SHA256
`d13b63e38305945976e6cc17c4c13798217c14f8fd9ff5d9c938b60c18b3fcf1`,
decorates `load_native_receiver()` with `lru_cache(maxsize=1)` and no key.
Its packet/source/producer digest checks therefore run only on the first
load in a process. After warm-up, a changed dependency digest is not checked
by a later direct service call. Across newly constructed engine instances,
the proposal can also pin new packet bytes while the selector returns the
old cached receiver. The original proposal pins omit
`apoly/theory309_integral.py`, the native packet's producer.

I reproduced the warm-check bypass without modifying any file:

```python
from unittest.mock import patch
import theory309_selection as m
m.load_native_receiver.cache_clear()
original = m.load_native_receiver()
with patch.object(m, 'file_sha', return_value='simulated-digest-change'):
    cached = m.load_native_receiver()
    assert cached is original
```

Observed cache state was `hits=1, misses=1, maxsize=1, currsize=1`. The cache
was cleared afterward. This is a freshness/provenance-boundary defect, not a
counterexample to the frozen finite certificate or the nonlinear-section
theorem. The main agent accepted the finding and chose a separately versioned
uncached, hard-pinned service, preserving the committed original code and
packet. Final acceptance requires independent review of that correction and
regenerated uncommitted receipts. No mutation-based test touched user data.

## 2. Preliminary publication checks before the correction

I read the specification, interface and probe code, current facade, manual
and configuration snapshots, main integration, halo and policy records,
all ten grammar rows and all seven coordinate rows. At this revision:

| Layer | Parent | Addition | Target |
|---|---:|---:|---:|
| nodes | 28,168 | 15 | 28,183 |
| edges | 30,448 | 22 | 30,470 |
| higher cells | 5,867 | 1 | 5,868 |
| proof routes | 169,729 | 7 | 169,736 |
| residual signatures | 5,672 | 7 | 5,679 |
| grammar | 44,988 | 10 | 44,998 |
| coordinates | 915 | 7 | 922 |

The 22 work addresses are40132–40153. Every atlas delta byte hash,
record count and contiguous ordinal range was checked independently. The
Theory308 atlas, grammar and coordinate parent manifests were byte-identical
to the campaign baseline. The live manual/configuration equalled their
Theory309 snapshots. The main agent is separately running full historical
reconstruction; these local checks are not falsely labelled that traversal.

Three executable grammar rows expose only literal receiver inputs; the seven
mathematical schemas have null executors and retain explicit premises. The
Q-matrix retraction service does not claim Chow realization. F2 sharp-class
equivariance is separated from vector equivariance and additivity. Integral
chain reduction is separated from spectral truncation, regular cell collapse
and native attaching-map realization. Coordinates preserve exact carriers,
coefficients and distinct grading labels; the curve twists0,−1,−2 and
degree16 stack transfer agree with the independent source audit.

All four standing clients and their15 hard obligations remain present. The
three unaffected clients have no-change receipts, and AC is additional rather
than a replacement for condensed-perfectoid. Three dependent origin families,
post-proof probes, absent holdouts and the closed training gate are explicit;
neither learned improvement nor automatic source-record binding is asserted.

Pre-correction receipt hashes retained for audit:

- interface code: `04cf8fd24a2c3dae999500615339b6dd7623d2bb61c043c1417ecedd67dd2077`
- native probes: `f2424df4485af0a616e6cda8f7b02018a4dcd3fc292c8809513efb09e52e5fe8`
- publication: `ad887b1b03c0b8f5fcb84d32858355fae7306656562ab0dd28d7bc173394d935`
- atlas manifest: `07cd4f2bc0c7efd6da736c2ea835cee549e296cbb2209955cbd3f23c57a5bd87`
- grammar manifest: `bbf14d2b8d3d66d8e647eb35e6efdc3a421f20a23b997a8ca49b1360d481919f`
- coordinate metadata: `c3423365e0f0e8d1a90e7ee8b53c3af285a8aea5c0c6a61cbffeb4f45f94a3ef`

The parent explicitly requested a pause of final publication acceptance while
it constructs the versioned correction. No other mathematical authority or
schema mismatch was found in this preliminary pass.

## 3. Versioned freshness correction independently verified

The separately versioned `apoly/theory309_selection_v2.py`, SHA256
`6ad85b0b4ca601f3509f68863a5d6874f190a5d7a09d60707bd84013c2c1876d`,
removes the receiver cache. It hashes the actual packet bytes against the
reviewed fixed digest before parsing those same bytes, and rechecks every
listed source and producer on every call. The current interface imports v2
and includes both v2 and the integral producer in its dependency closure.
Its corrected interface hash is
`ed31ade9e9edf7ea1cac7ca3ab176f6cbe55163ca6745f519de0c0855856a097`.

I independently ran all four tests in `apoly/test_theory309_freshness.py`
(SHA256 `7f9ba904631bc220e4d5566cbfd1d27c4bdbee981168caa97a90e1b38d7f7147`)
using system Python with bytecode writing disabled. All passed: valid
fixtures agree with v1; warm producer drift rejects; altered packet bytes
reject after warm-up; a poisoned legacy cache cannot contaminate v2.
These tests use mocks and do not alter source, evidence or mirror files.

The original selector and integral packet were byte-identical to committed
HEAD `59e65142a488ad935ad405692071902631d3e856`. The original probe receipt
is retained as `theory309-pre-freshness-native-probes.json` with its original
SHA256 `f2424df4485af0a616e6cda8f7b02018a4dcd3fc292c8809513efb09e52e5fe8`.
The original test receipt is retained as `theory309-pre-freshness-tests.json`,
SHA256 `e6d61a5c0abde1247a4aa30021bd204c819ba35bc05b31d134a130d653fcee2d`.
Only uncommitted derived drafts were regenerated; no tracked deletion or
historical campaign evidence deletion was observed. The correction and
provenance distinction are disclosed in `theory309-freshness.md`.

The runtime finding is resolved. Final publication acceptance still awaits
the regenerated manifest/probe checks below, rather than treating the old
staged manifest hashes as current evidence.

## 4. Final regenerated publication acceptance

The revised publication is accepted within the scoped mathematical and
operational claims. The only concrete runtime finding in Section1 is resolved
by the independently tested v2 boundary. No other blocking issue remains.

I independently checked the final atlas delta byte hashes, every appended
ordinal/count, all new edge endpoints and higher-cell incidences, all ten
grammar input/output sorts against the specification, the three-only
executable flags, and the null executors on the seven mathematical schemas.
All seven coordinate rows agree between JSON metadata and JSONL; their shape,
labels, raw-value, shape and semantic hashes verify. The22 work addresses and
their document/evidence pins verify. In total140 nested new-publication
path/SHA pairs covering64 distinct paths were checked, together with all358
source pins of the current native proposal. Both v2 and the integral producer
are present in those proposal pins.

The final counts equal the table in Section2:15 nodes,22 edges,1 higher cell,
7 routes,7 residuals,10 grammar rows,7 coordinates,22 work addresses.
The target grammar has44,998 rows; coordinates total922; current services
are166 rules and172 interfaces with54 catalogue objects. The corrected probe
receipt has three constructed instances and six receiver/coefficient
rejections. The current test receipt reports33 tests; I personally reran the
four freshness regressions, not every inherited mathematical test.

The Theory308 atlas, grammar, coordinate and reviewed-registry parent files
remain byte-identical to the campaign baseline, and the new manifests only
append to their retained parent links. No old collection is rewritten by
these deltas. The root-owned complete materialization/prefix comparison and
eight CLI tests are separate validation obligations; this report does not
misrepresent its structural/digest audit as execution of those tests.

I also independently checked28 nested pins in the regenerated halo, policy
and probe receipts. All four client obligation lists and normalized residual
ASTs exactly equal their v31 specifications, for15 unchanged hard gates.
The three dependent origin families, unavailable independent holdouts,
post-proof status and disabled training/return-conditioning/reinforcement/
weight export remain explicit. Current manual/configuration byte-match their
immutable snapshots, and the manual now explicitly selects the freshness-
checked v2 service. Existing mathematical non-claims remain intact.

Final pins:

| Artifact | SHA256 |
|---|---|
| publication receipt | `ad887b1b03c0b8f5fcb84d32858355fae7306656562ab0dd28d7bc173394d935` |
| atlas manifest | `c7fc98d9b6ccdde6e0ec5359e978759c05d3de3a46d015389541ddb73320aaa5` |
| grammar manifest | `791b8e38d9d7843bd4220ad0e1cb9a96096a9e3aa32eaa1954db14ed62b211ca` |
| coordinate metadata | `6241aa2330395ba189b023be52b5ba206581a510ece3d4b9c7619804c22566db` |
| corrected native probes | `88c625a6264da5991e7d4793cf9914207cc1d0e3225f9473eb8c7730e9a3627f` |
| corrected test receipt | `d4b583bd28463c254b41c537983047480665c89d5d2b26ea91f5e3fef0de6581` |
| main integration | `4cdcd8527fcff70366af6c27e4160303237eebb2b608a63d13e749110aa5c7b0` |
| conditioned halo | `0917c93ebf3a21f281b5f7462981e4914067ba882405d5dbc3d3a9c98217213f` |
| policy | `acc14b2d69f2dcbd4e79127c7786f6247ff783dace45f15ecadc55f5071df76d` |
| manual snapshot | `fefe5a29bb9a19bf50191a403b63405389d02428705f0e2c4599b9ebd798d4f8` |
| configuration snapshot | `be3c0eb61c226309acb5bcbd9ca6aaffaf69f6174f06c0ae1db3e557b3627d24` |
| freshness correction disclosure | `3cc88318a99142bc19bc3be27d8174d8a773b937a248491e17ef608129ba2777` |

Final atlas semantic digest:
`70ce87bd7c4c338b396f182dbbf9161795bf6c9892f4dc6a92bedd988610333f`.
Final grammar target digest:
`9f9cb1090ac970033248da7f114bf414d1a5be55a903ac3470b2e64ad434f00f`.
The publication summary's own byte hash is unchanged because its counts,
paths and specification are unchanged; the separately pinned final manifest,
probe and coordinate hashes above distinguish the revised evidence.
