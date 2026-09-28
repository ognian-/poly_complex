# Theory307 — independent interface and publication review

Baseline `0babea95b68e7fe89f9d30822aa42ebd320e68b2`.
This is a read-only review of main-owned interfaces/publication, with only
this review file written. No publisher, atlas, grammar, or live configuration
was edited by the reviewer. `automatic_promotions=0`.

Verdict: **no remaining blocker in the reviewed interface authority,
publication delta, IDs, pins, counts, or current manual/configuration**.
The main agent owns the full historical-prefix reconstruction and end-to-end
live CLI validation; this review does not claim to have duplicated those.

## Reviewed versions

| File | SHA256 |
| --- | --- |
| `apoly/theory307_interfaces.py` | `e2c9f4bc18926b72773fe55710516ed32f1d471bc9d3534488fe56cfe0e1ef8e` |
| `apoly/test_theory307_interfaces.py` | `3710dcab2375e1bc2342fe6b14ff80f8cac27d3ff66c5903d6204a4805aa2b8e` |
| `apoly/theory307_publish.py` | `44f4ef22d1dc9f9903e2cff1265b224e530e0b4c598dd617b5bbb916d2133ce5` |
| `theory307-publication-spec.json` | `45d4f4721b58b1e6f1fe2987cce0f7d5b79ca878a5dfc0aebb88178c7a8d485b` |
| `theory307-publication.json` | `ab010373a04f40d29e076f563409668e73c05ef740fb3870ccf59c6b3c3cd2bc` |
| `search-manual.md` | `87949eab1c83d3872db2ec060ddfb8d202c8251fb9619efec6939e8304cf7698` |
| `search-current.json` | `986d4d1a2bca430fb6393753572c435bcc77a4fcc7f48c7141338ecd94b78452` |

During review, the initial publisher consumed `theory307-publication-spec.json`
but named an absent `-spec-v2.json` in its publication pin. This was reported
to the main agent and corrected before publication. The reviewed final
publisher consumes and pins the same existing spec; its emitted hash matches.

## 1. Executable versus geometric authority

Exactly three new literal interfaces are registered:

- rational sign projectors on explicitly supplied commuting rational
  involutions;
- one-sided projector repair on actual finite rational matrices satisfying
  the required idempotent, corner, and one-sided nesting equations;
- fixed-positive-metric symmetric energy coupling on literal component
  pencils and declared dual ports.

Their names, input sorts, output sorts, wrappers, and receiver strings agree
between the interface declarations, supplied examples, and executable grammar
rows. All require coefficient Q. Wrong coefficient and historical/source-only
receiver names fail certification rather than generating implicit bindings.
No norm-lattice, saturation, actual Chow-correspondence, or native cellular
gluing constructor was silently added to the executable registry.

In the published eight-row grammar delta, only those three rows have
`semantic_executable=true`. The five remaining rational singular-tau,
boundary-repair, norm-frame, native-norm-orbit, and retained-port schemas have
no executor and explicitly lack an executable native binding. All atlas nodes
also remain non-executable scoped records. Guards preserve the difference
between a finite representation, a realized matrix calculation, actual Chow
identities, native integral isometries, and a rational-pencil spring.

The port output explicitly denies native cellular gluing. Its retained
characteristic factors suffice for the declared spectrum, not arbitrary
future-port incidence. The updated manual explicitly states this limitation.
The inherited integral/radical results remain mathematical schemas and a
Sage companion, not a source-ID-to-cycle or saturation service.

## 2. Targeted interface checks

The three supplied interface tests passed in0.018s under the audited runtime:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory307_interfaces
```

An independent targeted SearchEngine instance containing the three new rules
and their declared raw sorts checked question translation, proposal creation,
goal-bound execution, reviewer/evidence fields, and a checker budget of1.
All three valid examples returned `constructed`; all six wrong-receiver or
wrong-coefficient variants returned `no-certificate`. This tests the new
rule boundary, not a claim about every inherited rule or an autonomous
discovery evaluation.

Additional direct public-metric probes reject True, False,0.5,`"1+1"`,
`"1e1000000000"`, and the integer2^513 before symbolic parsing. The rational
literal adapter therefore enforces the stated512-bit cap and does not pass
expression strings to SymPy. Component records subsequently enforce exact
keys, shapes, symmetric energies/coupling, and positive metrics.

One bounded API distinction was checked and communicated: zero aggregate
internal ports are available in the Python companion using a0-by0 SymPy
coupling, while the current literal JSON interface rejects `coupling: []`.
The current advertised positive-port examples all work; the review does not
claim that the companion-only empty-coupling case is an executable JSON
example. This does not affect the composition theorem or the published tests.

## 3. Parent addresses, counts, and actual emitted delta

The predecessor atlas ends at work40092, its grammar length is44971, and its
coordinate count is904. The spec has7 components,5 coordinates,8 schemas,
and19 fine-grained work records. Independent arithmetic agrees with the
actual emitted publication:

| Collection | Parent | New | Total |
| --- | ---: | ---: | ---: |
| Nodes | 28141 | 13 | 28154 |
| Edges | 30407 | 20 | 30427 |
| Higher cells | 5865 | 1 | 5866 |
| Proof routes | 169715 | 7 | 169722 |
| Residual signatures | 5658 | 7 | 5665 |
| Grammar rules | 44971 | 8 | 44979 |
| Coordinates | 904 | 5 | 909 |

Works are40093–40111, and new grammar IDs are exactly P44972–P44979.
The19 work addresses are explicitly recovery granularity, not19 independent
new theorems. The161-rule/167-interface live declaration is the inherited
158/164 plus the three new rules/interfaces; the54-object catalogue and
historical source-role count279845 are inherited, not newly manufactured
native bindings.

I read the emitted delta files, checked their exact new collection lengths
and within-delta ID uniqueness, and verified every new edge endpoint against
the actual predecessor/current nodes it references. The inherited
`t306-lattice`, `t306-metric`, `t306-Prym`, `t306-search`, and `t306-halo`
IDs exist with their case-sensitive spellings. All incidences of the new
higher cell resolve to actual new edge IDs. The five coordinate records
retain their carrier, coefficient, scope, and provenance; their semantic,
raw-value, and shape hashes recompute exactly.

All emitted publication parent, publisher, and spec pins match the current
files. New atlas evidence/scoped-receipt/adjudication pins checked here also
match. The publisher constructs target collections by concatenating old
collections with typed deltas, checks collisions, pins the parent manifests
and semantic targets, and refuses to overwrite a pre-existing unequal output.
Full reconstruction of every inherited prefix and all target semantic digests
is intentionally left to the main-owned validator already running.

## 4. Manual/configuration and remaining validation boundary

The current configuration selects theTheory307 backend and its atlas, grammar,
coordinate registry, and inherited operational review registry. Both live
files match their campaign-local snapshots byte-for-byte. The new manual
lists the actual three receiver strings and payload fields, component/port/
probe budgets, rational cap, finite-versus-geometric authority distinctions,
and the need to retain future coupling ports. Historical manual blocks are
labeled previous extensions rather than silently rewritten as current
capabilities. The existing launcher explains the audited interpreter,
absolute paths under the glibc wrapper, and independent goal/reviewer/evidence/
budget fields.

The actual newly emitted atlas/grammar/coordinate pins were available and
checked before freezing this review. End-to-end current CLI recipes and the
full historical-prefix reconstruction remain main-owned and must appear in
the final validation receipt; this file is not a substitute for those checks.
No other publication change is requested.
