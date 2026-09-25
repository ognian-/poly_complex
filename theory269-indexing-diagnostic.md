# Theory269 — bounded read-only indexing diagnostic

Scope: explain the unusually expensive concurrent live CLI validation,
without launching another full index, rerunning a benchmark, editing an
implementation, or signaling the main-owned processes. This is successor
planning, not a performance improvement or speedup result.

The main agent reported three processes, PIDs 3497645, 3497647, and
3497682, running `query`, `coordinates`, and `interfaces`, with roughly
five minutes of CPU and 7–8 GB RSS each. Those resource figures were
**reported by the main agent**, not independently sampled by this
diagnostic. At the first independent `ps` check all three PIDs were
already absent. The main subsequently reported that its complete
seven-command validation passed. No process was interrupted.

The earlier independent search suite took 99.636 seconds in total,
including its actual live-backend test and thirteen other tests. That
number is not a separately measured initialization time and is not a
controlled sequential-versus-concurrent comparison.

## Directly observed implementation and data

1. [The CLI constructs a full live backend](apoly/atlas_search.py#L212)
   before branching between query, coordinates, interfaces, and native
   commands (lines 212–225). Consequently even `interfaces`, which only
   needs the supplied-object registry and registered interface templates,
   pays the source-index initialization cost.
2. [ConfiguredQuestionSearch](apoly/theory260_search.py#L29) eagerly builds
   metadata rows for all atlas, grammar, and coordinate records (lines
   38–51), then reads, decompresses, splits, and parses the entire reviewed
   registry (lines 51–55). `gzip -l` reported **66,637,751 compressed
   bytes and 1,173,562,311 uncompressed bytes** for
   `adjudication/theory267/operational-records-v1.jsonl.gz`.
3. [TextIndex](apoly/theory258_search.py#L20) allocates row dictionaries,
   per-record token sets, and token-to-record posting sets (lines 20–29).
   Its construction is not streaming query evaluation.
4. [The inherited Theory267 live backend](apoly/theory267_live_search.py#L39)
   then reconstructs **both** metadata and reviewed text indexes as
   `DeterministicTextIndex` instances (lines 45–47). The existing and
   replacement index coexist while each replacement is constructed. The
   subclass changes query accumulation order but inherits the same index
   constructor. Thus tokenization/posting construction is performed again;
   this behavior predates Theory269.
5. The [persistent atlas cache](apoly/persistent_federated_atlas.py#L23)
   caches a SQLite atlas projection, not these Python text indexes. A
   digest-specific constructor lock exists in ConfiguredQuestionSearch
   lines 33–37. Reading the already existing cache with `sqlite3 -readonly`
   returned `build_seconds=18.761213913`. This is the cache's recorded
   construction duration, not a fresh measurement of the whole command.
6. Theory269's published delta is small: **91 atlas records, three grammar
   productions, and five coordinates**, for 99 new records. The current
   atlas has 236,625 records; adding its 44,464 grammar productions and
   559 coordinates gives 281,648 metadata records. The large reviewed
   registry remains the existing Theory267 file.
7. [The new annotation function](apoly/theory269_source_annotations.py#L4)
   loops over exactly three supplied clarifications and at most two
   existing indexes (lines 8–17). It changes named row annotations, and
   deep-copies only a supplied small coordinate supplement. It neither
   ingests the whole corpus again nor builds another index. The live
   subclass calls it after inherited initialization (Theory269 live
   lines 24–27).

The companion JSON pins all these sources and published manifests. The
SQLite metadata was read from the existing disposable cache associated
with the pinned Theory269 atlas digest; no cache was created or changed
by this diagnostic.

## Bounded conclusion

The source inspection identifies a concrete, already-existing expensive
path: eager whole-corpus JSON parsing, Python text-index allocation, and
repeated text-index construction **once per CLI process**. Separate CLI
processes do not share those Python objects, so running three commands
concurrently duplicates that state. The 99-record delta and six-or-fewer
annotation lookups do not explain a new corpus-scale ingestion loop.
Nothing in these inspected paths suggests unbounded Theory269 recursion
or repeated source expansion; the reported validation did terminate.

The diagnosis does **not** apportion the observed runtime or peak RSS among
decompression, JSON parsing, tokenization, posting allocation, cache
construction, source hashing, or query work. Nor does it establish active
paging, memory-bandwidth contention, CPU scheduling contention, or their
individual effects. Concurrent multi-GB allocation makes these plausible
contributors, but there was no per-process profile, memory trace, or
controlled concurrency experiment. The 18.761-second cache datum alone
does not account for the reported multi-minute command durations.

## Successor questions, not implemented changes

A bounded future maintenance task can test lazy source initialization for
`interfaces`, constructing deterministic text indexes directly once,
streaming the reviewed registry while avoiding the complete decoded-record
list, and reusing one initialized backend across several read-only
requests. Each change needs output/pin/authority-equivalence tests and an
explicitly timed and memory-measured comparison. Sequential validation is
also a possible operational control, not a demonstrated speedup.

No such implementation or experiment occurred here. This receipt does not
claim lower runtime, reduced memory, statistical generalization, changed
search authority, or benchmark progress. `automatic_promotions=0`.
